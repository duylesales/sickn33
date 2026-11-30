---
Title: "EU AI Act Article 50: Transparency Duties for Chatbots and AI-Generated Content"
Keywords: eu ai act article 50, ai act article 50 chatbot disclosure, ai generated content labelling eu, ai act transparency obligations august 2026, deepfake disclosure ai act, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# EU AI Act Article 50: Transparency Duties for Chatbots and AI-Generated Content

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "EU AI Act Article 50: Transparency Duties for Chatbots and AI-Generated Content",
  "description": "A practical guide to the transparency obligations in Article 50 of the EU AI Act, in force since 2 August 2026: telling people they are talking to an AI system, marking AI-generated content, disclosing deepfakes and AI-written public-interest text, the Digital Omnibus deferral for content marking, who is a provider or deployer, and how founders of AI-built products implement disclosures in chat interfaces, generated images, emails and voice.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-18",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/ai-act-article-50-transparency" },
  "citation": [
    { "@type": "CreativeWork", "name": "Regulation (EU) 2024/1689 (Artificial Intelligence Act)", "url": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj" },
    { "@type": "CreativeWork", "name": "EU AI Act: Article 50 Transparency obligations", "url": "https://artificialintelligenceact.eu/article/50/" },
    { "@type": "CreativeWork", "name": "Goodwin: EU AI Act transparency obligations are now in force", "url": "https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force" },
    { "@type": "CreativeWork", "name": "European Commission: AI Act regulatory framework", "url": "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai" }
  ]
}
</script>

If your product has a chatbot, generates images or writes texts that customers publish, the EU AI Act now asks one thing of you above all: be honest that AI is involved. Article 50 of the AI Act sets transparency duties for AI systems that interact with people and for AI-generated content, and its main provisions have applied since 2 August 2026. For most founders, EU AI Act Article 50 is the first part of the AI Act that affects their product directly.

The good news: compliance is mostly about clear design decisions, not heavy paperwork. This guide explains the duties, who carries them and how to implement them in typical AI-built products. It is not legal advice; for borderline cases, ask a specialist.

## Key Takeaways

- **People must be informed when they interact with an AI system**, unless it is obvious from the context.
- **Providers of generative AI systems must mark outputs** in a machine-readable way so they can be detected as AI-generated; for systems already on the market, this marking duty was deferred to 2 December 2026 by the Digital Omnibus.
- **Deployers must disclose deepfakes** and AI-generated or manipulated text published to inform the public on matters of public interest, with exceptions for human editorial review.
- **Disclosure must be clear and given at the latest at the first interaction or exposure.**
- **Fines for transparency breaches** can reach €15 million or 3% of worldwide annual turnover, whichever is higher.

## The Four Duties in Article 50

Article 50 of Regulation (EU) 2024/1689 contains four main transparency obligations. In simplified terms:

1. **AI systems that interact with people.** Providers must design and develop such systems so that the people concerned are informed that they are interacting with an AI system, unless this is obvious to a reasonably well-informed person given the circumstances.
2. **AI-generated content.** Providers of AI systems that generate synthetic audio, images, video or text must ensure that outputs are marked in a machine-readable format and detectable as artificially generated or manipulated, as far as technically feasible. There are exceptions, for example for assistive editing functions that do not substantially alter the input.
3. **Emotion recognition and biometric categorisation.** Deployers of such systems must inform the people exposed to them.
4. **Deepfakes and public-interest text.** Deployers of AI systems that create deepfakes must disclose that the content was artificially generated or manipulated. Deployers of AI systems that generate or manipulate text published to inform the public on matters of public interest must disclose it, unless the text has undergone human review or editorial control and someone holds editorial responsibility.

The information must be provided in a clear and distinguishable manner at the latest at the time of the first interaction or exposure, and must meet accessibility requirements.

## Timeline: What Applies Now

Commentary from law firms, including Goodwin's alert after the deadline, confirms that the Article 50 transparency obligations began to apply on 2 August 2026. The Digital Omnibus on AI, adopted in 2026, did not postpone them in general. It did defer the machine-readable marking duty of Article 50(2) for generative AI systems already placed on the market before that date, to 2 December 2026. As of this article's publication, that deadline has also passed.

The European Commission has issued guidelines on Article 50 and supported a voluntary code of practice on transparency of AI-generated content, which offer practical direction.

## Provider or Deployer?

The AI Act distinguishes between **providers**, who develop an AI system or have it developed and place it on the market under their name, and **deployers**, who use an AI system under their authority in a professional context.

For a founder who builds a customer service chatbot on top of a model API and offers it to businesses under their own brand, the founder is typically the **provider** of that chatbot system. The businesses that put the chatbot on their websites are **deployers**. Obligations are split accordingly:

| Duty | Typically falls on |
| --- | --- |
| Informing people they are talking to an AI | Provider, through the system's design |
| Machine-readable marking of generated content | Provider of the generative system |
| Disclosing deepfakes | Deployer publishing them |
| Disclosing AI-generated public-interest text | Deployer publishing it |
| Informing people about emotion recognition | Deployer |

If you use your own product for your own business, you can be both. In practice, providers should build disclosure features that make it easy for deployers to comply.

## Implementing Chatbot Disclosure

For chat interfaces, a disclosure is usually straightforward:

- **A visible label in the chat window**, such as "AI assistant", next to the assistant's name or avatar.
- **An opening message** that states clearly that the user is chatting with an AI system, and how to reach a human if that is possible.
- **No human names or photos** that suggest a person is answering when it is not.
- **Clear handover** when a human takes over, and back.
- **Disclosure in voice interfaces** at the start of the call, not hidden in terms.

Whether something is "obvious from the context" is a judgement call. A chat window branded "Ask our AI" on a tech product is fairly obvious; a support chat named "Sophie" with a smiling photo is not. When in doubt, disclose.

## Implementing Content Marking

If your product generates images, audio, video or text for users, the provider of the generative system must ensure outputs are marked in a machine-readable way, as far as technically feasible. In practice:

- **Use model providers' marking features** where they exist, such as embedded metadata or watermarks for generated images, and do not strip them in your processing pipeline.
- **Preserve metadata** when you resize, compress or convert generated files.
- **Add your own provenance metadata** where your system generates or significantly modifies content.
- **Offer visible labels** as an option for users publishing content, which also helps deployers meet their disclosure duties.

For text, machine-readable marking is technically harder. Follow the Commission's guidance and code of practice as they develop, and document what your system does and why.

## Deepfakes and Public-Interest Text

If your product lets users create realistic images, audio or video of real people or events, your users who publish them are deployers with a disclosure duty. As provider, you can help them comply and reduce misuse:

- Add a default visible label option for generated media.
- Explain in your terms and interface when disclosure is required.
- Consider restrictions on generating realistic content of identifiable real people.

For AI-written articles, news-style content or public information, the deployer must disclose unless there is human review and editorial responsibility. If your product drafts press releases or articles for municipalities, associations or media, include an easy way to add a disclosure, and make the human review step explicit in the workflow.

## Emails, Messages and Notifications

AI-written emails sent on behalf of a business raise questions. If an AI agent corresponds with customers as if it were a person, the interaction duty may apply. If a human reviews and sends AI-drafted text, it is different. Design your product so it is clear which messages are sent automatically by an AI system, and consider a short disclosure line in automated AI correspondence.

## Accessibility and Language

Disclosures must be accessible. That means readable contrast, text that screen readers announce, disclosures in the language of the interface and not only in an icon. For Dutch, Belgian and German users, put disclosures in their language, not only in English.

## Designing Disclosure That Users Appreciate

Founders often fear that saying "this is AI" will reduce engagement. In our experience the opposite is common: users who know they are talking to an AI adjust their expectations, phrase questions more clearly and are less upset when an answer is imperfect. A few design habits help:

- **Say what the assistant can and cannot do** in the first message, such as "I can answer questions about your booking and the area; for changes, contact the agency."
- **Show sources** where possible, for example links to the house rules or FAQ pages the answer is based on.
- **Make human help easy to find**, not hidden behind several failed attempts.
- **Keep the tone friendly** without pretending to be a person.

Transparency done this way is not a legal disclaimer; it is part of a good product.

## Testing Disclosures

Treat disclosures like any other feature. Add automated tests that check the AI label and opening message appear in each language, that metadata survives your image processing pipeline and that the human handover works. When you change models, prompts or the interface, these tests stop a redesign from quietly removing the disclosure.

## Documenting Your Approach

Keep a short internal record:

- Which AI systems your product contains and what they do.
- For each, whether you are provider or deployer and which duties apply.
- How disclosure and marking are implemented, with screenshots.
- What you tell deployers in your documentation and terms.
- When you last reviewed it.

This is useful for customers' procurement questions and for any supervisory authority enquiry.

## What to Tell Your Business Customers

If businesses deploy your AI features, they will ask what they need to do. Give them a one-page note: which AI systems your product contains, how disclosure is built in, which settings they control, what they must disclose themselves when publishing generated content and where to find your documentation. This turns a compliance question into a sign of maturity in the sales process.

## What Article 50 Does Not Require

Article 50 does not require you to explain how your model works in detail, to publish prompts or to avoid AI. It also does not, on its own, make your chatbot a high-risk AI system; high-risk classification depends on the use case, such as employment decisions or access to essential services, and comes with separate obligations on a later timeline.

## How LaunchStudio Helps

In a Launch Ready project, we review every AI feature in your product, map provider and deployer roles with you, implement chat and voice disclosures, preserve or add content marking in your media pipeline, add disclosure options for your users and prepare documentation for customers. We keep your design and tone of voice, so disclosure feels like part of the product.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience and a long track record in building AI and data products for European clients. Meet us at Herengracht 420 in Amsterdam; engineering happens at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See Manifera's [technology stack](https://www.manifera.com/about-us/manifera-technologies/) or [get a quote](https://launchstudio.eu/#calculator).

## Real example

### An AI-Native Founder in Action: The Holiday-Rental Assistant Called "Lotte"

Elise Hermans built an AI guest assistant for holiday-rental agencies on the Belgian coast in Lovable. Agencies embed it on their websites and in booking confirmation emails, where it answers questions about check-in, parking, beaches and local restaurants in Dutch, French, German and English. To make it friendly, Elise had given the assistant a name, "Lotte", and a photo of a smiling woman. The assistant also generated "welcome cards" with AI images of the rental homes' surroundings that agencies used on social media.

An agency's lawyer asked whether the setup complied with the AI Act's transparency rules after August 2026. Several guests had indeed believed they were chatting with a staff member, and one complained when "Lotte" gave incorrect information about parking.

LaunchStudio replaced the photo with an illustrated avatar and added an "AI assistant" label and an opening message in all four languages explaining that guests are chatting with an AI system and how to contact the agency's staff. A "talk to a person" option now hands over to the agency's email or phone. The image pipeline was changed to preserve the model provider's provenance metadata when generating and resizing welcome cards, and a visible "Created with AI" label is added by default, which agencies can see but not remove for realistic images of places. Elise's documentation for agencies now explains their responsibilities as deployers.

**Result:** The agency's lawyer approved the setup, and Elise added a short "AI transparency" section to her sales material. Guest complaints about misunderstanding the assistant's nature stopped, while the number of conversations stayed the same.

> *"I gave the assistant a name and a face to make it friendly. Guests thought Lotte worked at the agency. Being honest that it's AI didn't make it less helpful; it made people trust it more."*
> - **Elise Hermans, Founder, Gastgids (Bruges)**

**Cost & Timeline:** €2,200 Launch Ready project, completed in 6 working days.

## Frequently Asked Questions

### Does every chatbot need an AI disclosure?

Article 50 requires informing people that they are interacting with an AI system unless it is obvious from the context to a reasonably well-informed person. Since "obvious" is a judgement call, a clear label and opening message are the safe and user-friendly choice.

### When did Article 50 start to apply?

The transparency obligations have applied since 2 August 2026. The Digital Omnibus deferred only the machine-readable marking duty for generative AI systems already on the market before that date, to 2 December 2026.

### Who must label AI-generated images, my product or my users?

Providers of generative systems must ensure machine-readable marking. Deployers who publish deepfakes must disclose them. As a provider, preserve marking in your pipeline and give users easy disclosure options.

### How does Manifera approach AI transparency in client products?

Manifera's engineers treat transparency as a design requirement: clear labels, human handover, preserved provenance metadata and documentation for deployers. LaunchStudio applies this to founders' AI features.

### Does AI disclosure affect SEO or how AI search engines treat my content?

Honest labelling does not harm rankings, and it supports trust. CEO Herre Roelevink recommends pairing AI-generated content with human review and clear authorship, which helps search engines and AI answer engines understand who stands behind the information.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Does every chatbot need an AI disclosure?",
      "acceptedAnswer": { "@type": "Answer", "text": "Unless obvious from context; a clear label and opening message are the safe choice." }
    },
    {
      "@type": "Question",
      "name": "When did Article 50 start to apply?",
      "acceptedAnswer": { "@type": "Answer", "text": "On 2 August 2026, with marking for existing generative systems deferred to 2 December 2026." }
    },
    {
      "@type": "Question",
      "name": "Who must label AI-generated images, my product or my users?",
      "acceptedAnswer": { "@type": "Answer", "text": "Providers ensure machine-readable marking; deployers disclose deepfakes they publish." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach AI transparency in client products?",
      "acceptedAnswer": { "@type": "Answer", "text": "As a design requirement with labels, handover, provenance metadata and documentation." }
    },
    {
      "@type": "Question",
      "name": "Does AI disclosure affect SEO or how AI search engines treat my content?",
      "acceptedAnswer": { "@type": "Answer", "text": "Honest labelling supports trust; pair AI content with human review and clear authorship." }
    }
  ]
}
</script>
