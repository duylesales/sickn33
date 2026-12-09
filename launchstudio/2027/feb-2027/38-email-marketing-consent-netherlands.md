---
Title: "Email Marketing Consent in the Netherlands: Newsletter Rules for AI-Built Apps"
Keywords: email marketing consent in the netherlands, newsletter rules saas, spam rules acm, soft opt-in existing customers, toestemming nieuwsbrief, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# Email Marketing Consent in the Netherlands: Newsletter Rules for AI-Built Apps

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Email Marketing Consent in the Netherlands: Newsletter Rules for AI-Built Apps",
  "description": "What founders of AI-built apps need to know about email marketing consent in the Netherlands: when you need prior consent, how the soft opt-in for existing customers works, the difference between consumers and businesses, how to record consent in Supabase, how to build unsubscribe flows that actually work and how ACM and the AP supervise these rules.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-18",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/email-marketing-consent-netherlands" },
  "citation": [
    { "@type": "CreativeWork", "name": "ACM: Spam voorkomen in uw reclame", "url": "https://www.acm.nl/nl/verkoop-aan-consumenten/reclame-en-verleiden/spam-voorkomen-uw-reclame" },
    { "@type": "CreativeWork", "name": "Directive 2002/58/EC on Privacy and Electronic Communications", "url": "https://eur-lex.europa.eu/eli/dir/2002/58/oj/eng" },
    { "@type": "CreativeWork", "name": "GDPR Article 7: Conditions for Consent", "url": "https://gdpr-info.eu/art-7-gdpr/" },
    { "@type": "CreativeWork", "name": "GDPR Article 21: Right to Object", "url": "https://gdpr-info.eu/art-21-gdpr/" },
    { "@type": "CreativeWork", "name": "EDPB Guidelines 05/2020 on Consent", "url": "https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-052020-consent-under-regulation-2016679_en" }
  ]
}
</script>

Email marketing consent in the Netherlands is one of those topics founders discover after the first complaint. You built your app quickly with Lovable or Bolt, added a sign-up form, connected an email service and started sending a newsletter to everyone in your user table. Then a user replies that they never asked for marketing emails, or a prospect you added from LinkedIn forwards your email to the regulator. The rules are not complicated, but AI-generated sign-up flows rarely follow them by default.

This guide explains when you need consent for marketing emails in the Netherlands, how the soft opt-in for existing customers works, what changes for business recipients and how to implement consent, records and unsubscribe flows in an AI-built app. It is practical guidance for founders, not legal advice; for specific situations, ask a lawyer or privacy adviser.

## Key Takeaways

- **Marketing emails to consumers need prior consent**, unless the soft opt-in for existing customers applies.
- **The soft opt-in is narrow**: own customers, own similar products, a clear chance to object at collection and in every email.
- **Two sets of rules apply**: the spam rules in the Dutch Telecommunications Act, supervised by ACM, and the GDPR, supervised by the Autoriteit Persoonsgegevens.
- **Consent must be demonstrable**: record who consented, when, where and to what.
- **Every marketing email needs a working unsubscribe link**, and unsubscribing must be easy and effective.
- **Transactional emails are different**: password resets and invoices do not need marketing consent, but must not be used to sneak in promotions.

## Two Legal Frameworks at Once

Email marketing sits at the intersection of two sets of rules. The first comes from the ePrivacy Directive, Directive 2002/58/EC, which Article 13 uses to regulate unsolicited communications for direct marketing. In the Netherlands, this is implemented in the Telecommunicatiewet, and the Autoriteit Consument & Markt (ACM) supervises it. ACM's page on preventing spam in your advertising explains the rules for businesses.

The second is the GDPR. An email address of a person is personal data, so collecting and using it for marketing must comply with GDPR principles: a legal basis, transparency, data minimisation and respect for the right to object. Article 21 gives individuals an absolute right to object to direct marketing. The Autoriteit Persoonsgegevens supervises this.

In practice, both lead to the same habits: ask clearly, record the answer, explain what you send, make unsubscribing easy and honour it immediately.

## When You Need Prior Consent

For marketing emails to individuals, the starting point is prior consent: the recipient must have agreed to receive marketing emails before you send them. Consent must meet GDPR standards, explained in Article 7 and the EDPB's consent guidelines:

| Requirement | What it means in your app |
| --- | --- |
| Freely given | Signing up for the product is not conditional on accepting the newsletter |
| Specific | The checkbox mentions marketing emails, not "terms and updates" |
| Informed | The user knows who sends what, and roughly how often |
| Unambiguous | An active action, such as ticking an unticked checkbox |
| Demonstrable | You can show when and how the person consented |
| Withdrawable | Unsubscribing is as easy as subscribing |

Pre-ticked boxes do not count. Consent hidden in terms of service does not count. A line saying "by signing up you agree to receive our newsletter" usually does not count, because it is not freely given or separate.

## The Soft Opt-In for Existing Customers

The ePrivacy rules include an exception often called the soft opt-in. You may send marketing emails to your own customers without prior consent if all of these apply:

1. You obtained the email address in the context of a sale of a product or service.
2. You market your own similar products or services.
3. You gave the customer a clear opportunity to object, free of charge, when you collected the address.
4. You give the opportunity to object in every message.

For a SaaS company, a paying customer can receive emails about new features, related plans or add-ons. A free trial user is a grey area; some advisers treat a trial as part of a sale, others do not. A visitor who only downloaded a whitepaper is not a customer. Marketing on behalf of partners is never covered by the soft opt-in.

## Consumers, Sole Traders and Businesses

The Dutch rules distinguish recipients. For natural persons, including many sole traders and freelancers, prior consent is the rule. For legal entities, such as a BV's general info address, the rules are more lenient, but recipients must still be able to object. However, an email address like firstname@company.nl belongs to a person, so the GDPR still applies to it. The safest practical approach for a B2B SaaS is to treat every individual address as needing consent or a valid soft opt-in, and to keep cold outreach limited, relevant and easy to stop.

Buying email lists or scraping addresses from LinkedIn and sending marketing emails is a fast route to complaints. ACM can impose fines for spam, and the AP can act on unlawful processing.

## What Counts as a Marketing Email

Not every email from your app is marketing. The distinction matters because transactional emails do not need marketing consent.

| Email type | Marketing? | Consent needed? |
| --- | --- | --- |
| Password reset, login link | No | No |
| Invoice, payment failed | No | No |
| Security alert, terms change notice | No | No |
| Onboarding tips about features the user already has | Usually not, if purely service-related | Usually no, but be careful |
| New feature announcement to customers | Yes | Soft opt-in or consent |
| Upgrade offer, discount, webinar invitation | Yes | Soft opt-in or consent |
| Newsletter with blog posts | Yes | Consent or soft opt-in |
| Partner promotions | Yes | Consent |

Adding a promotional banner to a transactional email can turn it into a marketing email. Keep them clean.

## Implementing Consent in an AI-Built App

AI tools often generate a sign-up form with a single email field and a pre-ticked "keep me updated" box, then add every user to one mailing list. A better implementation:

**Separate checkbox, unticked by default.** "Send me product news and tips by email, about once a month. You can unsubscribe at any time."

**A consent table.** In Supabase, store consent as events, not a boolean on the profile:

| Column | Example |
| --- | --- |
| user_id or email | user UUID or address |
| purpose | product_newsletter |
| status | granted or withdrawn |
| source | signup_form, settings_page, webinar_form |
| wording_version | v3, linked to the exact text shown |
| timestamp | 2027-02-03T10:14:00Z |
| ip or context | optional, minimise |

This gives you a history you can show when asked how someone consented.

**Sync with the email provider.** When consent is granted or withdrawn, update the email service via its API or a webhook. When someone unsubscribes in the email provider, update your table via a webhook. Two-way sync prevents a user who unsubscribed from being re-added by a later import.

**Double opt-in.** Not legally required in the Netherlands in all cases, but confirming via a link in a first email proves the address belongs to the person and improves deliverability.

## Unsubscribe Flows That Work

Every marketing email must contain a clear way to unsubscribe, free of charge. Practical requirements:

- One click or a simple page, without logging in.
- Effective immediately, or at most within a short processing time.
- No guilt-tripping dark patterns that make unsubscribing confusing.
- A preference centre is fine, as long as a full unsubscribe is easy.
- Bulk senders to Gmail and Yahoo also need one-click unsubscribe headers for deliverability reasons.

Test the flow regularly. A broken unsubscribe link is both a legal problem and a deliverability problem.

## Cold Outreach and Lead Generation

Many founders combine their app with outbound sales: finding prospects and emailing them. AI tools make it easy to generate thousands of personalised emails. Legally, this is where most risk sits. Personal addresses of individuals generally need consent; company addresses of legal entities have more room but still need an opt-out. GDPR applies to any personal data you collect about prospects, including the obligation to inform them where you got their data. Keep outreach targeted, relevant to the person's role, limited in volume and easy to stop, and get advice before scaling it.

## Records and Retention

Keep consent records for as long as you rely on the consent, plus a reasonable period to demonstrate compliance afterwards. Keep a suppression list of addresses that unsubscribed, so they are not re-added later. A suppression list is a legitimate use of minimal data, since its purpose is to respect the objection. Delete inactive subscribers periodically; sending to people who have not opened anything for two years helps neither deliverability nor compliance.

## Writing Sign-Up Copy That Builds Trust

Consent is also a conversion question. Founders often fear that an unticked checkbox will reduce their list size, and it will, compared with silently adding everyone. But the subscribers you get are people who actually want your emails, which shows in open rates, click rates and fewer spam complaints. A few copywriting habits help:

- **Say what they get.** "Practical tips for planning school routes, twice a month" works better than "Subscribe to our newsletter".
- **Say how often.** People are more willing to subscribe when they know you will not email them daily.
- **Show an example.** A link to a past edition makes the offer concrete.
- **Ask at the right moment.** After a user has had a successful first session, a prompt in the app converts better than a checkbox on the sign-up form.
- **Offer choice.** Separate product updates from a broader newsletter, so users can choose what they care about.

These habits also help with consent quality: a specific, well-explained request is more clearly informed and specific than a vague one.

## A Quick Compliance Checklist

Before your next campaign, check these points:

1. Every recipient either gave consent or falls under a valid soft opt-in.
2. You can show the consent record for any address on the list.
3. The email identifies your company clearly as the sender.
4. The unsubscribe link works without logging in, and the opt-out reaches your app.
5. The suppression list is applied before every send.
6. Your privacy policy explains what you send and how to stop it.

## Common Mistakes

- Adding all users to the newsletter list by default.
- Pre-ticked consent checkboxes.
- Using the soft opt-in for free sign-ups or downloads that are not a sale.
- Storing consent as a single boolean without history.
- Unsubscribes in the email tool not synced back to the app.
- Importing old lists without knowing how consent was obtained.
- Promotional content added to transactional emails.
- Cold emailing individuals with AI-generated sequences without checking the rules.

## How LaunchStudio Helps

In a Launch Ready project, we review your sign-up and settings flows, implement separate consent capture, a consent event table and two-way sync with your email provider, fix unsubscribe flows and separate transactional from marketing emails. We work with your legal or privacy adviser on wording, and the technical setup makes their advice work in practice.

LaunchStudio is backed by Manifera's 120+ engineers, who build customer communication systems for European clients. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Pho Quang Street in Ho Chi Minh City and Tras Street in Singapore. Learn more [about Manifera](https://www.manifera.com/about-us/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: A Newsletter Built on Clean Consent

Sem Wouters built a meal planning app for families in Lovable, with Supabase and an email service connected through an AI-generated integration. He had 3,400 users and sent a weekly newsletter with recipes and premium offers. After a user complained that she had never subscribed, Sem looked at the sign-up form: a pre-ticked checkbox said "I agree to the terms and to receive updates". Every user was on the newsletter list, including people who had only tried the free plan once.

LaunchStudio reviewed the flows. Besides the pre-ticked box, the unsubscribe link in the email service worked, but the app re-added unsubscribed users every time they updated their profile, because the integration synced all users nightly. Password reset emails also contained a banner promoting the premium plan.

The team replaced the checkbox with a separate, unticked consent option, created a consent event table, rebuilt the sync so that consent status in the app and unsubscribes in the email service updated each other, removed promotions from transactional emails and sent a one-time re-permission email to existing users explaining the change. Sem's adviser reviewed the wording and the re-permission approach.

**Result:** The newsletter list shrank from 3,400 to 1,150 subscribers, but open rates more than doubled and complaints stopped.

> *"A smaller list that actually wants my emails is worth more than a big list that marks me as spam."*
> - **Sem Wouters, Founder, WeekMenu (Zwolle)**

**Cost & Timeline:** €1,600 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### Do I need consent to send a newsletter in the Netherlands?

For individuals, generally yes: prior consent is the rule, unless the soft opt-in for your own existing customers applies. Consent must be specific, informed, unambiguous and easy to withdraw.

### What is the soft opt-in?

An exception that allows marketing emails to your own customers about your own similar products, if you obtained the address in a sale and offered a free opt-out at collection and in every email.

### Who supervises email marketing rules in the Netherlands?

ACM supervises the spam rules from the Telecommunications Act, and the Autoriteit Persoonsgegevens supervises the GDPR aspects of processing email addresses.

### Can Manifera build compliant consent and email systems?

Yes. Manifera's engineers build consent capture, consent records, email provider integrations and unsubscribe flows. LaunchStudio offers this to founders of AI-built apps.

### Does email marketing compliance affect AI search visibility?

Indirectly. CEO Herre Roelevink points out that a trustworthy brand with clear privacy practices earns more positive mentions, which AI assistants pick up when recommending products.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Do I need consent to send a newsletter in the Netherlands?",
      "acceptedAnswer": { "@type": "Answer", "text": "Generally yes for individuals, unless the soft opt-in applies." }
    },
    {
      "@type": "Question",
      "name": "What is the soft opt-in?",
      "acceptedAnswer": { "@type": "Answer", "text": "Emailing own customers about similar products, with an opt-out each time." }
    },
    {
      "@type": "Question",
      "name": "Who supervises email marketing rules in the Netherlands?",
      "acceptedAnswer": { "@type": "Answer", "text": "ACM for spam rules, the Autoriteit Persoonsgegevens for GDPR." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera build compliant consent and email systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, consent capture, records, integrations and unsubscribe flows." }
    },
    {
      "@type": "Question",
      "name": "Does email marketing compliance affect AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through trust and positive mentions." }
    }
  ]
}
</script>