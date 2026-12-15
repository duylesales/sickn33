---
Title: "Legitimate Interest Assessment: A Founder's Guide for AI-Built SaaS and Webshops"
Keywords: legitimate interest assessment, gdpr article 6 1 f, lia template gdpr, legitimate interest vs consent, edpb guidelines 1/2024, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# Legitimate Interest Assessment: A Founder's Guide for AI-Built SaaS and Webshops

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Legitimate Interest Assessment: A Founder's Guide for AI-Built SaaS and Webshops",
  "description": "How to carry out a legitimate interest assessment under GDPR Article 6(1)(f) for features in apps built with Lovable, Bolt, v0 or Cursor: the three-step test from EDPB Guidelines 1/2024, reasonable expectations, fraud prevention and direct marketing under Recital 47, the right to object and how to document an LIA.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-21",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/legitimate-interest-assessment" },
  "citation": [
    { "@type": "CreativeWork", "name": "EDPB Guidelines 1/2024 on processing of personal data based on Article 6(1)(f) GDPR", "url": "https://www.edpb.europa.eu/public-consultations/guidelines-12024-on-processing-of-personal-data-based-on-article-61f-gdpr_en" },
    { "@type": "CreativeWork", "name": "GDPR Article 6: Lawfulness of processing", "url": "https://gdpr-info.eu/art-6-gdpr/" },
    { "@type": "CreativeWork", "name": "GDPR Recital 47: Overriding legitimate interest", "url": "https://gdpr-info.eu/recitals/no-47/" },
    { "@type": "CreativeWork", "name": "GDPR Article 21: Right to object", "url": "https://gdpr-info.eu/art-21-gdpr/" },
    { "@type": "CreativeWork", "name": "Directive 2002/58/EC on privacy and electronic communications", "url": "https://eur-lex.europa.eu/eli/dir/2002/58/oj" }
  ]
}
</script>

A legitimate interest assessment is the document that shows why you are allowed to process personal data without asking for consent. Founders building with Lovable, Bolt, v0 or Cursor add features quickly: product analytics, fraud checks, onboarding emails, error tracking, AI summaries of customer conversations. Each of these processes personal data, and each needs a legal basis under GDPR. Consent banners are not the answer for everything, and contracts do not cover every purpose. For many everyday features, the right basis is legitimate interest, but only if you can show that you weighed your interest against the people whose data you use.

This guide explains how legitimate interest works, how to run the three-step test the European Data Protection Board describes and how to document it in a way that holds up when a customer, investor or regulator asks.

## Key Takeaways

- **Legitimate interest is one of six legal bases** in GDPR Article 6(1), point (f).
- **It requires a three-step test**: a legitimate interest exists, the processing is necessary for it and the individual's rights do not override it.
- **Reasonable expectations are central**: would people expect this processing given their relationship with you?
- **Recital 47 names fraud prevention and direct marketing** as possible legitimate interests, but they still need assessment.
- **People can object** to processing based on legitimate interest, and to direct marketing at any time.
- **Write it down**: a short legitimate interest assessment per purpose is your evidence.

## Where Legitimate Interest Fits

GDPR Article 6(1) lists six legal bases: consent, contract, legal obligation, vital interests, public task and legitimate interests. For a startup, the practical choice is usually between three:

| Legal basis | Typical use in a SaaS or webshop | Key condition |
| --- | --- | --- |
| Contract | Creating accounts, delivering the service, processing orders and payments | Processing is necessary to perform the contract with the person |
| Consent | Non-essential cookies, marketing to people with no customer relationship, optional data sharing | Freely given, specific, informed, unambiguous and withdrawable |
| Legitimate interest | Security, fraud prevention, basic product analytics, service improvement, some direct marketing to customers | Passes the three-step test and respects the right to object |

Legitimate interest is flexible, which is why it is popular, and also why regulators expect a careful assessment. It cannot be used to justify anything you find commercially useful.

## The Three-Step Test

The EDPB's Guidelines 1/2024 on processing based on Article 6(1)(f), now in version 2.0 with a legitimate interest assessment flowchart as an annex, set out three cumulative conditions. All three must be met.

### Step 1: Is there a legitimate interest?

The interest must be lawful, clearly and precisely articulated and real and present, not speculative. "Preventing account takeover attacks on our platform" qualifies. "Possibly using data for future AI features" does not.

GDPR Recital 47 gives examples. It states that processing strictly necessary for preventing fraud constitutes a legitimate interest, and that processing for direct marketing purposes may be regarded as carried out for a legitimate interest. It also notes that a legitimate interest could exist where there is a relevant and appropriate relationship, such as when the person is a client of the controller.

### Step 2: Is the processing necessary?

Necessity means the processing is genuinely needed to achieve the interest and that less intrusive alternatives would not work as well. Ask:

- Could you achieve the goal with less data, anonymised data or aggregated data?
- Could you keep it for a shorter time?
- Could you limit who sees it?

For example, product analytics may be necessary to understand which features are used, but recording full sessions including form inputs is rarely necessary for that purpose.

### Step 3: Do the individual's interests override yours?

This is the balancing test. Consider:

- **Reasonable expectations.** Recital 47 says the existence of a legitimate interest needs careful assessment, including whether the person can reasonably expect, at the time and in the context of collection, that processing for that purpose may take place. Where people do not reasonably expect further processing, their interests may override yours.
- **Nature of the data.** Sensitive data, children's data and financial data weigh heavily.
- **Impact.** Could the processing lead to discrimination, financial loss, embarrassment or loss of control?
- **Safeguards.** Pseudonymisation, short retention, access controls, transparency and an easy opt-out can tip the balance.

## Worked Examples From AI-Built Apps

### Security logging and fraud prevention

Logging logins, IP addresses and suspicious activity to protect accounts is a clear legitimate interest, users expect it and it is necessary. With sensible retention, such as 90 days for detailed logs, and restricted access, it usually passes.

### Product analytics

Counting feature usage and measuring funnels can be a legitimate interest for improving the service. Using a privacy-friendly analytics setup, without cross-site tracking, with IP truncation and short retention, strengthens the balance. Note that if analytics relies on non-essential cookies or similar device storage, ePrivacy rules may require consent regardless of the GDPR legal basis.

### Session replay

Recording users' screens and inputs is much more intrusive. Some uses, such as debugging specific errors with masking of inputs and limited sampling, may pass. Recording every session in full, including sensitive forms, is hard to justify without consent.

### Email to existing customers

Sending existing customers information about similar products or features can be a legitimate interest under Recital 47. Electronic marketing is also governed by the ePrivacy Directive, which allows email marketing to existing customers for similar products when they were given the chance to object at collection and in every message. Always include an easy unsubscribe link.

### AI processing of customer content

Summarising support tickets with an AI provider to help your team respond faster may be a legitimate interest, but consider what the tickets contain, whether the provider retains or uses the data, whether customers would expect it and what safeguards apply. Using customer content to train your own models is a different purpose that needs its own assessment, and often a different basis.

## The Right to Object

Article 21 GDPR gives people the right to object, on grounds relating to their particular situation, at any time to processing based on legitimate interest. You must then stop unless you demonstrate compelling legitimate grounds that override their interests, or the processing is needed for legal claims. For direct marketing, the right to object is absolute: when someone objects, you must stop.

In your app, this means:

- An easy way to opt out of marketing emails, such as an unsubscribe link and a setting in the account.
- A way to opt out of optional analytics where practical.
- A process for handling objection requests sent by email.
- Mentioning the right to object clearly in your privacy notice.

## Documenting the Assessment

A legitimate interest assessment does not need to be long. One page per purpose usually works:

1. **Purpose**: what you do and why, in plain language.
2. **Interest**: the specific legitimate interest.
3. **Data and people**: which data categories, about whom.
4. **Necessity**: why this processing is needed and which less intrusive options you considered.
5. **Balancing**: reasonable expectations, impact and safeguards.
6. **Outcome**: proceed, proceed with changes or do not proceed.
7. **Review date**: when you will look at it again.

Link each assessment to your records of processing and your privacy notice, which must state that you rely on legitimate interest and what the interest is.

## When an Assessment Says No

A good assessment sometimes concludes that legitimate interest does not work. That is not a failure; it tells you to change the feature or choose a different basis. Typical outcomes:

- **Reduce the data**: collect fewer fields, aggregate results or shorten retention until the balance works.
- **Add safeguards**: masking, pseudonymisation, access restrictions or an opt-out.
- **Switch to consent**: for optional, intrusive or unexpected processing, ask people explicitly and respect their choice.
- **Drop the feature**: occasionally the honest answer is that the benefit does not justify the intrusion.

Recording these decisions is just as valuable as recording approvals. It shows that your assessments are real, not a formality to justify whatever you planned.

## Explaining Legitimate Interest in Your Privacy Notice

Your privacy notice must tell people which legal basis you rely on for each purpose and, for legitimate interest, what that interest is. AI-generated privacy policies often list all six legal bases in a single paragraph without linking them to purposes, which tells readers nothing. A clearer approach is a small table with the purpose, the data, the legal basis and, where relevant, the specific legitimate interest. Mention the right to object next to every legitimate interest purpose and explain how to exercise it. Clear notices also make it easier for people to reasonably expect the processing, which strengthens your balancing test.

## Reviewing Assessments Over Time

An assessment reflects the feature as it was when you wrote it. Products change: a new field is added to a form, an analytics tool adds a feature, an AI provider changes its retention terms or you start selling to a new type of customer. Each of these can shift the balance.

Set a review date on every assessment, typically once a year, and revisit it earlier when:

- The data collected for the purpose changes.
- A new provider or tool is involved.
- You receive complaints or objections about the processing.
- Your customer base changes, for example toward vulnerable groups or children.
- Regulators publish new guidance, such as updated EDPB guidelines.

Keeping assessments short makes them easy to update, which is far better than a long document nobody touches again.

## Making It Part of Product Development

The easiest time to assess legitimate interest is before a feature ships. Add a short question to your feature checklist: does this feature process personal data for a new purpose? If yes, write or update the assessment and check the privacy notice. When an AI tool suggests adding an analytics, replay or enrichment service, that is your cue.

## Common Mistakes With a Legitimate Interest Assessment

- Using legitimate interest for everything without writing assessments.
- Describing the interest vaguely, such as "business purposes".
- Skipping the necessity step and collecting more data than needed.
- Ignoring reasonable expectations for new uses of existing data.
- Forgetting that cookies and device storage may still require consent under ePrivacy rules.
- Not offering a working way to object.

## How LaunchStudio Helps

LaunchStudio maps the personal data flows in your AI-built app, identifies which features rely on legitimate interest, reduces data where the balance is weak, adds technical safeguards such as masking, retention limits and opt-outs and provides the technical facts for your assessments and privacy notice. Your lawyer or privacy adviser finalises the legal analysis; we make sure the product matches it.

LaunchStudio is powered by Manifera, a software development company with more than 11 years of experience building production systems that handle personal data for European clients. Manifera's office on Tras Street in Singapore and its development centre in Ho Chi Minh City support the team, with client contact at Herengracht 420 in Amsterdam. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Every Feature on "Legitimate Interest"

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Apeldoorn runs a booking platform for driving schools, built with Lovable and Supabase. The privacy notice says all processing is based on legitimate interest. A large driving school chain asks for the underlying assessments before signing. None exist.

The review lists seven purposes: account management, payments, security logging, product analytics, full session replay, marketing emails to former students and AI summaries of instructor notes about students. Account management and payments move to the contract basis. Security logging passes the three-step test with 90-day retention. Analytics passes after switching to a cookieless setup with truncated IP addresses. Session replay fails the balance in its current form and is limited to masked error sessions. Marketing to former students is restricted to recent customers with a working opt-out. The AI summaries are redesigned to exclude health remarks and use a provider configuration without training on the data.

**Result:** seven short assessments, an accurate privacy notice and a deal that moves forward.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: adding analytics to a SaaS) What is a legitimate interest assessment?

It is a documented three-step test showing that you have a legitimate interest, that the processing is necessary for it and that the individual's rights do not override it. It supports processing under GDPR Article 6(1)(f).

### (Scenario: choosing a legal basis) When should I use consent instead of legitimate interest?

When processing is optional, intrusive or unexpected, such as non-essential cookies or marketing to people without a customer relationship. Consent must be freely given and can be withdrawn.

### (Scenario: email marketing to customers) Can I send marketing emails based on legitimate interest?

Recital 47 says direct marketing may be a legitimate interest, but ePrivacy rules also apply. Existing customers can often receive emails about similar products if they could object at collection and in every message.

### (Scenario: preparing for enterprise customers) How does Manifera support privacy by design in client projects?

Manifera's engineers map data flows, minimise data, add safeguards and document technical measures. LaunchStudio applies this to AI-built apps.

### (Scenario: a user objects to processing) What happens when someone objects?

You must stop unless you show compelling legitimate grounds that override their interests, or need the data for legal claims. For direct marketing, you must always stop.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is a legitimate interest assessment?",
      "acceptedAnswer": { "@type": "Answer", "text": "A documented three-step test of interest, necessity and balancing under Article 6(1)(f)." }
    },
    {
      "@type": "Question",
      "name": "When should I use consent instead of legitimate interest?",
      "acceptedAnswer": { "@type": "Answer", "text": "For optional, intrusive or unexpected processing." }
    },
    {
      "@type": "Question",
      "name": "Can I send marketing emails based on legitimate interest?",
      "acceptedAnswer": { "@type": "Answer", "text": "Often for existing customers and similar products, with an opt-out, subject to ePrivacy rules." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera support privacy by design in client projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "By mapping data flows, minimising data and adding safeguards." }
    },
    {
      "@type": "Question",
      "name": "What happens when someone objects?",
      "acceptedAnswer": { "@type": "Answer", "text": "Stop unless compelling grounds exist; always stop for direct marketing." }
    }
  ]
}
</script>
