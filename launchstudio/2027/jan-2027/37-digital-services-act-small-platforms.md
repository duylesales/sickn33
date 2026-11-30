---
Title: "Digital Services Act for Small Platforms: Notice-and-Action Duties Explained"
Keywords: digital services act for small platforms, digital services act small platforms, dsa notice and action, dsa micro small enterprise exemption, marketplace illegal content reporting, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: SaaS Founder Scale-Up
---

# Digital Services Act for Small Platforms: Notice-and-Action Duties Explained

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Digital Services Act for Small Platforms: Notice-and-Action Duties Explained",
  "description": "A practical guide to the EU Digital Services Act for founders of small marketplaces, communities and platforms with user content: which obligations apply to every hosting service, what the exemption for micro and small online platforms covers and what it does not, how to build a notice-and-action mechanism, statements of reasons, points of contact, terms and conditions and the product features an AI-built platform needs.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-19",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/digital-services-act-small-platforms" },
  "citation": [
    { "@type": "CreativeWork", "name": "Regulation (EU) 2022/2065 (Digital Services Act)", "url": "https://eur-lex.europa.eu/eli/reg/2022/2065/oj" },
    { "@type": "CreativeWork", "name": "European Commission: Digital Services Act questions and answers", "url": "https://digital-strategy.ec.europa.eu/en/faqs/digital-services-act-questions-and-answers" },
    { "@type": "CreativeWork", "name": "European Commission: The Digital Services Act", "url": "https://commission.europa.eu/strategy-and-policy/priorities-2019-2024/europe-fit-digital-age/digital-services-act_en" }
  ]
}
</script>

If your product lets users post listings, reviews, comments, photos or profiles that others can see, you are running a hosting service in the eyes of EU law. Since 17 February 2024, the Digital Services Act has applied to all online intermediaries, including small ones. Many founders have heard that small companies are exempt. That is only partly true: the exemption covers a specific set of obligations for online platforms, while several basic duties apply to everyone. The Digital Services Act for small platforms is therefore less about heavy compliance and more about a handful of features your product should have.

This guide explains what applies to a small marketplace or community, what the exemption covers and how to build the necessary features. It is not legal advice.

## Key Takeaways

- **The DSA applies to all intermediary services**, including small hosting services and online platforms, since 17 February 2024.
- **Every hosting service must offer a notice-and-action mechanism** for illegal content and give reasons when it restricts content or accounts.
- **Micro and small online platforms are exempt** from the additional platform obligations in Section 3, with limited exceptions, and from the marketplace-specific obligations.
- **Basic duties apply regardless of size**: points of contact, a legal representative for non-EU providers and clear terms and conditions.
- **AI-built platforms usually lack the tooling**: reporting forms, moderation queues, decision records and notifications.

## Who Counts as What

The DSA distinguishes several layers of services:

- **Intermediary services**: mere conduit, caching and hosting.
- **Hosting services**: storing information provided by users, such as a website with user uploads.
- **Online platforms**: hosting services that also disseminate user content to the public, such as marketplaces, social networks, review sites and public communities.
- **Very large online platforms and search engines**: those with very large numbers of users in the EU, with the heaviest obligations.

A marketplace where sellers publish listings that anyone can browse is an online platform. A B2B tool where users store documents visible only to their own team is a hosting service but typically not an online platform, because content is not disseminated to the public.

## The Exemption for Micro and Small Platforms

Article 19 of the DSA states that the section on additional obligations for online platforms, Section 3, does not apply to providers of online platforms that qualify as micro or small enterprises under the EU's definition, with the exception of one provision on reporting information about users. The exemption continues for twelve months after a company loses that status. A similar exemption applies to the section with obligations for platforms that allow consumers to conclude contracts with traders, the marketplace rules.

Under the EU definition, small enterprises generally have fewer than 50 staff and annual turnover or balance sheet not exceeding €10 million, and micro enterprises fewer than 10 staff and €2 million. Check the exact criteria, including how partner and linked enterprises are counted.

## What the Exemption Does Not Cover

The exemption is for Section 3 and the marketplace section, not for the obligations that apply to all intermediaries and all hosting services. Those include, in simplified form:

- **Points of contact** for authorities and for users, published and easy to find.
- **A legal representative in the EU** if you are established outside the EU but offer services in it.
- **Terms and conditions** that explain any restrictions you impose on user content, including content moderation policies and tools, in clear language.
- **Notice-and-action mechanisms** that let anyone report content they consider illegal, as hosting services must provide.
- **Statements of reasons** to users whose content or accounts you restrict, explaining the decision.
- **Cooperation with orders** from authorities to act against illegal content or provide information.

Transparency reporting obligations also exist for intermediaries, with exemptions for micro and small enterprises in many cases; check which apply to you.

## Building a Notice-and-Action Mechanism

The DSA expects hosting services to make it easy to submit notices about specific content that someone considers illegal. A good mechanism for a small platform:

1. **A "Report" button** on every piece of user content: listings, reviews, comments, profiles, images.
2. **A form** asking for the reason, an explanation of why the content is considered illegal, the exact location of the content (captured automatically), the reporter's name and email, and a statement that the information is accurate. The DSA allows some exceptions to identifying information for specific offences.
3. **A confirmation** to the reporter that the notice was received.
4. **A moderation queue** where you or your team review notices, see the content and its context and decide.
5. **A decision** with options such as no action, removal, restriction of visibility, suspension of the account or other measures defined in your terms.
6. **A notification** to the reporter about the decision.
7. **A statement of reasons** to the affected user, explaining what was decided, on which basis, whether automated means were used and how they can seek redress.
8. **A record** of every notice and decision.

Even a two-person team can run this with simple tooling. The point is that notices do not disappear into an inbox.

## Statements of Reasons in Practice

When you remove a listing or suspend a user, they must receive a clear explanation. A useful template covers:

- What was restricted, such as a listing removed or account suspended for 30 days.
- The facts and circumstances, such as a notice received from a user or detection by your own review.
- Whether automated tools were involved.
- The legal or contractual ground: which law or which rule in your terms.
- What the user can do: contact you to contest the decision, and other redress options.

Build this into your moderation tool so each decision generates the message, rather than writing emails by hand.

## Terms and Conditions That Match Reality

Your terms must describe restrictions on user content and how you moderate, including any automated tools and the internal complaint process if you operate one. AI-built products often use copied terms that mention policies and tools that do not exist, or omit the ones that do. Align them with what your product actually does.

## AI Moderation and the DSA

Many founders use AI to flag or filter content: classifying listings, detecting spam or screening images. That is allowed and often wise, but be transparent about it in your terms and statements of reasons, keep a human in the loop for consequential decisions where feasible and log which decisions were automated. Mistaken automated removals generate complaints, and the DSA expects you to handle them fairly.

## Marketplace-Specific Considerations

For platforms that let consumers buy from traders, the DSA's marketplace rules include trader traceability, collecting and verifying information about traders, and design requirements so traders can display mandatory consumer information. Micro and small platforms are exempt from that section, but other laws still apply: consumer law requires traders to identify themselves, and tax rules such as DAC7 require platform operators to collect seller information for reporting. In practice, collecting basic trader information is sensible even when the DSA does not require it.

## Running Moderation as a Tiny Team

The obligations sound like they require a trust and safety department. For a small platform, a lightweight routine is enough, as long as it is consistent:

- **Check the moderation queue at fixed moments**, for example twice a day on weekdays and once at weekends, and set an alert for urgent categories such as threats or child safety.
- **Prepare decision templates** for the most common cases, so statements of reasons are quick to send and consistent.
- **Define escalation**: which cases need a second opinion or legal advice, and who decides.
- **Keep a short policy document** describing what you remove and why, with examples. It helps consistency and is the basis for your terms.
- **Review monthly**: number of notices, response times, decisions and complaints.

Most small platforms receive only a handful of notices per week. The routine matters more than the volume.

## Orders From Authorities

Authorities can send orders to act against specific illegal content or to provide information about specific users. Know in advance who receives such orders, how you verify that they are genuine and how quickly you can act. Store the order, your response and the date. Your points-of-contact page is where authorities will look first, so keep it current.

## When You Grow Out of the Exemption

The exemption ends twelve months after you no longer qualify as a small enterprise. At that point, additional obligations apply, such as an internal complaint-handling system, handling notices from trusted flaggers with priority, measures against misuse, specific transparency for online advertising and recommender systems, and protection of minors. Plan ahead: the features you build now, such as decision records and statements of reasons, make these later steps much easier.

## A Feature Checklist for AI-Built Platforms

| Feature | Applies to | Typical status in AI-built apps |
| --- | --- | --- |
| Report button on all user content | All hosting services | Often missing on reviews or profiles |
| Notice form with required fields | All hosting services | Usually a generic contact form |
| Moderation queue | All hosting services | Often an email inbox |
| Decision options and records | All hosting services | Ad-hoc deletion in the database |
| Statement of reasons messages | All hosting services | Rarely present |
| Points of contact page | All intermediaries | Often only a contact form |
| Terms describing moderation | All intermediaries | Often copied and inaccurate |
| Internal complaint system | Platforms above small size | Not needed yet for small ones |
| Trader information collection | Marketplaces above small size, plus other laws | Partial |

## How LaunchStudio Helps

In a Launch & Grow project, we add report buttons and notice forms to your user content, build a moderation queue with decision options, records and automated statement-of-reasons messages, publish a points-of-contact page and help you align your terms with how moderation actually works, together with your legal adviser. Where you use AI for moderation, we add logging and human review steps.

Behind LaunchStudio is Manifera's team of 120+ seasoned engineers, who have built platforms with user-generated content for European clients for over a decade. Meet us at Herengracht 420 in Amsterdam; engineering is done at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Explore Manifera's [web app development](https://www.manifera.com/services/web-app-develop/) or [describe your platform](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: A Camera Marketplace With Nowhere to Report a Stolen Lens

Tobias Keller runs a marketplace for second-hand camera gear in Cologne and the Rhineland, built with Bolt and Supabase. Private sellers and small shops list cameras and lenses; buyers contact them through the platform. With eight people on the team and modest turnover, the company qualified as a small enterprise.

A buyer discovered that a lens advertised on the platform matched one stolen from a photographer in Düsseldorf, with a matching serial number in a police report. There was no way to report the listing except a general contact form, which went to a shared inbox that nobody checked over the weekend. When the team finally removed the listing, the seller received no explanation, complained publicly, and the platform's terms turned out to describe a "trust and safety team" and "automated fraud detection" that did not exist.

LaunchStudio added a report button to every listing, seller profile and message thread, with a notice form capturing the reason, explanation, the content's location, the reporter's details and an accuracy statement. Notices now land in a moderation queue showing the listing, its history and the seller's other listings. Each decision, from no action to removal or account suspension, generates a statement of reasons with the ground and redress options, and every notice and decision is recorded. An AI classifier flags likely stolen-goods listings by comparing serial numbers against a list maintained by the team, with a human confirming every removal. A points-of-contact page was published, and Tobias's lawyer rewrote the terms to describe the actual moderation process.

**Result:** The next report of a suspicious listing was handled within two hours, with a clear message to the seller. Two camera shops that had hesitated to list on the platform joined, citing the visible reporting and moderation process.

> *"We thought being a small company meant the Digital Services Act didn't apply to us. It turned out the basics apply to everyone, and they're exactly what buyers and sellers expect anyway."*
> - **Tobias Keller, Founder, Kamerabörse (Cologne)**

**Cost & Timeline:** €3,600 Launch & Grow project, delivered in 11 working days, plus €49 per month for hosting and monitoring.

## Frequently Asked Questions

### Is my small marketplace exempt from the Digital Services Act?

Not entirely. Micro and small online platforms are exempt from the additional platform obligations in Section 3, with a narrow exception, and from the marketplace-specific section. Obligations for all intermediaries and hosting services, including notice-and-action and statements of reasons, still apply.

### What does a notice-and-action mechanism need to include?

An easy way to report specific content, a form capturing the reason, explanation, location and reporter details, confirmation of receipt, timely review, a decision, notification to the reporter and a statement of reasons to the affected user, with records kept.

### Can I use AI to moderate content?

Yes, but be transparent about it in your terms and decisions, log automated decisions and keep human review for consequential actions where feasible. Mistakes must be correctable through your complaint process.

### How does Manifera approach platforms with user-generated content?

Manifera's engineers design reporting, moderation queues, decision records and notifications as core features of platforms, not afterthoughts. LaunchStudio adds these to founders' AI-built marketplaces and communities.

### Does clear moderation help with SEO and AI visibility?

Yes. Platforms with visible reporting and moderation tend to host fewer spam and fraudulent listings, which protects search rankings and reputation. CEO Herre Roelevink advises founders to publish their moderation rules openly, so users, search engines and AI answer engines understand how the platform keeps content trustworthy.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is my small marketplace exempt from the Digital Services Act?",
      "acceptedAnswer": { "@type": "Answer", "text": "Partly; Section 3 and marketplace duties are exempt, but hosting obligations such as notice-and-action still apply." }
    },
    {
      "@type": "Question",
      "name": "What does a notice-and-action mechanism need to include?",
      "acceptedAnswer": { "@type": "Answer", "text": "Easy reporting, required fields, confirmation, review, decision, notifications and statements of reasons." }
    },
    {
      "@type": "Question",
      "name": "Can I use AI to moderate content?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, with transparency, logging and human review for consequential decisions." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach platforms with user-generated content?",
      "acceptedAnswer": { "@type": "Answer", "text": "Reporting, moderation and decision records are designed as core features." }
    },
    {
      "@type": "Question",
      "name": "Does clear moderation help with SEO and AI visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; fewer spam listings protect rankings, and published rules build trust." }
    }
  ]
}
</script>
