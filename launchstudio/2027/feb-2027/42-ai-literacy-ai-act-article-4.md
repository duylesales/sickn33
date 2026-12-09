---
Title: "AI Literacy Under the AI Act: What Article 4 Means for Small SaaS Teams"
Keywords: ai literacy under the ai act, ai act article 4, ai literacy training startup, ai act obligations small companies, ai-geletterdheid, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: SaaS Founder Scale-Up
---

# AI Literacy Under the AI Act: What Article 4 Means for Small SaaS Teams

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "AI Literacy Under the AI Act: What Article 4 Means for Small SaaS Teams",
  "description": "What AI literacy under the AI Act means for small SaaS companies that build with AI coding tools and ship AI features: who counts as provider or deployer, what Article 4 requires, why no certificate is needed, how to tailor training to roles, how to document it and how AI literacy prevents real production incidents in AI-built apps.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-20",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/ai-literacy-ai-act-article-4" },
  "citation": [
    { "@type": "CreativeWork", "name": "AI Act Article 4: AI Literacy", "url": "https://artificialintelligenceact.eu/article/4/" },
    { "@type": "CreativeWork", "name": "European Commission: AI Literacy Questions and Answers", "url": "https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers" },
    { "@type": "CreativeWork", "name": "Regulation (EU) 2024/1689 (AI Act)", "url": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj" },
    { "@type": "CreativeWork", "name": "European Commission: AI Act Service Desk", "url": "https://ai-act-service-desk.ec.europa.eu/en" },
    { "@type": "CreativeWork", "name": "European Commission: Regulatory Framework for AI", "url": "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai" }
  ]
}
</script>

AI literacy under the AI Act is one of the first obligations of the EU's AI regulation to take effect, and it applies far more broadly than most founders expect. You do not need to build a high-risk AI system for it to matter. If your SaaS company uses AI systems at work, such as AI coding assistants, chatbots or AI features in your own product, Article 4 asks you to make sure the people who operate and use those systems have sufficient AI literacy. For a small team building with Lovable, Bolt, Cursor or Claude, that is everyone.

This guide explains what Article 4 requires, who it applies to, what "sufficient" means for a small company, how to organise practical training and documentation and why AI literacy is about more than compliance: it is what prevents the most common production incidents in AI-built apps. It is practical guidance, not legal advice.

## Key Takeaways

- **Article 4 applies since 2 February 2025** to providers and deployers of AI systems, regardless of risk level.
- **Most SaaS companies are deployers**, because they use AI systems professionally, and many are also providers of AI features.
- **The duty is to take measures** to ensure, to their best extent, a sufficient level of AI literacy among staff and others operating AI on their behalf.
- **There is no mandatory certificate or exam.** The European Commission's Q&A confirms that internal records of training and guidance can suffice.
- **Tailor it to roles**: developers, support staff and sales need different knowledge.
- **AI literacy reduces real risks**: leaked secrets, unreviewed AI code, hallucinated answers to customers and data sent to the wrong providers.

## What Article 4 Says

Article 4 of the AI Act, Regulation (EU) 2024/1689, requires providers and deployers of AI systems to take measures to ensure, to their best extent, a sufficient level of AI literacy of their staff and other persons dealing with the operation and use of AI systems on their behalf. They must take into account the technical knowledge, experience, education and training of those people, the context in which the AI systems are used and the persons or groups on whom the systems are used.

The AI Act defines AI literacy as the skills, knowledge and understanding that allow providers, deployers and affected persons to make an informed deployment of AI systems and to gain awareness of the opportunities and risks of AI and possible harm it can cause.

## Provider or Deployer?

The AI Act distinguishes roles. For a small SaaS company:

| Situation | Role |
| --- | --- |
| Your developers use an AI coding assistant | Deployer of that AI system |
| Your support team uses an AI tool to draft replies | Deployer |
| Your product includes an AI feature built on a model API, offered under your name | Often provider of that AI system, and deployer when you use it internally |
| A customer uses your AI feature in their business | The customer is a deployer of your system |

Article 4 applies to both providers and deployers, so nearly every SaaS company using or offering AI is covered. The other obligations of the AI Act depend heavily on risk level and role; Article 4 does not.

## What "Sufficient" Means for a Small Team

The Commission's AI literacy Q&A makes clear that there is no one-size-fits-all approach. What is sufficient depends on the AI systems used, the risks involved and the people involved. For a small company building with AI tools, a reasonable baseline includes:

1. **General understanding**: what generative AI is, how it works at a high level, why it makes mistakes and hallucinates.
2. **Company-specific use**: which AI tools are approved, for what purposes and with what data.
3. **Risks in your context**: data protection, confidentiality, security of AI-generated code, bias and wrong answers to customers.
4. **Role-specific skills**: how developers review AI code, how support staff check AI-drafted answers, how product people design AI features responsibly.
5. **Transparency duties**: when users must be told they interact with AI, which relates to Article 50 obligations that apply later.

The Q&A also states that a certificate is not required and that companies can keep internal records of trainings or other guiding initiatives.

## AI Literacy by Role

| Role | Focus | Example topics |
| --- | --- | --- |
| Founders and managers | Governance and accountability | Which tools are approved, risk ownership, AI Act roles, customer commitments |
| Developers | Safe use of AI coding tools | Reviewing generated code, secrets in prompts, dependency hallucination, testing AI-written code, security patterns |
| Product designers | Responsible AI features | Explaining AI to users, fallback behaviour, human oversight, transparency labels |
| Support and success | Using AI for customer communication | Checking facts, not sharing personal data with unapproved tools, escalation |
| Sales and marketing | Accurate claims | Not overstating AI capabilities, using AI-generated content responsibly |
| Freelancers and agencies | Same as relevant internal role | Covered when they operate AI on your behalf |

## Why AI-Built Companies Need This Most

Companies that build their product with AI coding tools rely on AI at the core of their engineering. The most common incidents LaunchStudio sees in AI-built apps are AI literacy failures:

- A developer pastes production database credentials into a prompt.
- AI-generated code disables row level security to fix an error, and nobody notices.
- A dependency suggested by the AI does not exist or is a typosquatted package.
- An AI support bot gives customers wrong information about refunds.
- Customer documents are sent to an AI provider that is not covered by a data processing agreement.
- Nobody reviews code because "the AI wrote it and the tests pass".

Each of these is preventable with training that explains how AI tools fail and how to check their output.

## A Practical AI Literacy Programme

A small company does not need an elaborate programme. A practical setup:

**1. An AI use policy.** One or two pages: approved tools, allowed data, forbidden data such as secrets and special categories of personal data, review requirements and who to ask.

**2. A kickoff session.** One to two hours covering how generative AI works, its limitations, company policy and real examples of failures. Record it for new hires.

**3. Role-specific sessions.** For developers: a practical session on reviewing AI-generated code, security checks and testing. For support: checking AI drafts and handling personal data.

**4. Onboarding.** Add the policy and recordings to onboarding for employees and freelancers.

**5. Refreshers.** Short updates when tools, models or rules change, for example every six months.

**6. Records.** Keep a simple log: who attended what, when, and which materials were used.

## Documentation That Is Enough

You do not need a compliance department. Keep:

| Document | Content |
| --- | --- |
| AI tool inventory | Which AI systems are used, by whom, for what |
| AI use policy | Rules for use, data and review |
| Training log | Names, dates, sessions, materials |
| Materials | Slides, recordings, checklists |
| Review notes | When the programme was last updated |

This also prepares you for questions from enterprise customers, who increasingly ask how suppliers govern their use of AI.

## Enforcement and Timing

Article 4 has applied since 2 February 2025. The rules on supervision and penalties under the AI Act apply in phases, and national market surveillance authorities are responsible for enforcement. Even before a regulator asks, AI literacy matters in practice: if an incident occurs, for example a data leak caused by careless AI use, the lack of training and policy will weigh against you, both with customers and in other legal frameworks such as the GDPR. The Commission's AI Act Service Desk answers questions about how the rules apply.

## Linking AI Literacy to Your Product

If your product includes AI features, AI literacy also concerns your customers' use of your system, even though their staff are their responsibility. Good providers help deployers by:

- Explaining clearly what the AI feature does and does not do.
- Documenting known limitations and error rates.
- Providing guidance on human review of AI output.
- Labelling AI-generated content in the interface.

This reduces misuse and support load, and it becomes a selling point in procurement.

## Measuring Whether It Works

Training only matters if behaviour changes. A few simple indicators help you see whether your AI literacy efforts make a difference:

- **Secrets scanning alerts**: fewer API keys and credentials appearing in code, prompts or commits.
- **Code review findings**: fewer security issues found in AI-generated code during review, or issues found earlier.
- **Support quality**: fewer customer complaints about wrong answers from AI-assisted replies.
- **Tool inventory accuracy**: new AI tools appear in the inventory before they are used with customer data, not after.
- **Questions asked**: more people asking "is this tool allowed for this data?" is a good sign, not a bad one.

Review these indicators during your regular retrospective. If an incident happens, treat it as input for the next training session rather than as an individual failure. In a small team, a blameless approach encourages people to report mistakes early.

## Freelancers and External Partners

Article 4 covers "other persons dealing with the operation and use of AI systems on their behalf". For a small SaaS company, this often includes freelance developers, agencies and outsourced support teams. Make your AI use policy part of their onboarding, ask them to confirm they have read it and include basic expectations in contracts, such as not pasting confidential data into unapproved tools. When you work with a development partner, ask how they train their own engineers in the safe use of AI tools.

## A Sample AI Use Policy Outline

If you are starting from scratch, this outline covers the essentials in about two pages:

1. **Purpose**: why the company uses AI and what the policy protects.
2. **Approved tools**: named tools and account types, such as business plans with data processing agreements.
3. **Data rules**: what may be shared with which tool, with clear examples of forbidden data such as secrets, customer records and health information.
4. **Review rules**: AI-generated code, content and customer answers are always reviewed by a person before use.
5. **Transparency**: when customers must be told that AI is involved.
6. **New tools**: how to request approval for a new AI tool.
7. **Incidents**: what to do when something goes wrong, such as a secret pasted into a prompt.
8. **Training**: what everyone must complete and when.

## Common Mistakes

- Assuming Article 4 only applies to high-risk AI.
- Buying a generic online course and considering the duty done.
- No written policy on which AI tools may receive which data.
- Training only developers and forgetting support, sales and freelancers.
- No records of what was done.
- Treating AI literacy as a one-time event.

## How LaunchStudio Helps

LaunchStudio helps founders of AI-built products set up the practical side: an AI tool inventory, an AI use policy tailored to your stack, a developer session on reviewing AI-generated code and securing AI-built apps, and a simple training log. Combined with a Launch Ready security review, this turns AI literacy into concrete safeguards in your codebase.

LaunchStudio is backed by Manifera's 120+ engineers, who work with AI-assisted development every day and train teams in safe practices. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Pho Quang Street in Ho Chi Minh City and Tras Street in Singapore. Learn more [about Manifera](https://www.manifera.com/about-us/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: From Ad Hoc Prompts to an AI Policy

Wouter Pronk runs a seven-person SaaS company in Eindhoven that offers maintenance planning software for installation companies. The product was built largely with Cursor and Claude, and the team used ChatGPT, Copilot and two AI support tools. An enterprise prospect sent a supplier questionnaire with a section on the AI Act, asking how the company met its AI literacy obligation. Wouter had no answer, and a quick internal survey showed that team members used six different AI tools, some on personal accounts, and that customer data had been pasted into at least one of them.

LaunchStudio helped Wouter set up a lightweight programme. Together they created an inventory of AI tools, chose approved business accounts with data processing agreements, wrote a two-page AI use policy and held a recorded kickoff session. Developers got a practical session on reviewing AI-generated code, using real findings from a security review of their own codebase, including a disabled RLS policy and an API key in a client-side file. Support staff learned to check AI-drafted answers against the knowledge base.

A training log and the materials were stored in the company wiki, and the policy was added to onboarding for employees and freelancers.

**Result:** Wouter answered the questionnaire with concrete documentation, the enterprise deal closed and personal AI accounts were phased out within a month.

> *"The questionnaire forced us to do what we should have done anyway. The developer session alone found two real security issues."*
> - **Wouter Pronk, Founder, Planwerk (Eindhoven)**

**Cost & Timeline:** €2,400 Launch Ready project including AI policy, training sessions and security review, completed in 7 working days.

## Frequently Asked Questions

### Does Article 4 of the AI Act apply to small companies?

Yes. It applies to all providers and deployers of AI systems, regardless of size or risk level. Most companies using AI tools professionally are deployers.

### Do employees need an AI literacy certificate?

No. The European Commission's Q&A states that no certificate is required. Internal records of training and other measures can be sufficient.

### What should AI literacy training cover?

How AI works and fails, your approved tools and data rules, risks in your context and role-specific skills, such as reviewing AI-generated code or checking AI-drafted answers.

### Can Manifera help set up AI literacy and safe AI development?

Yes. Manifera's engineers apply AI-assisted development daily and help teams with policies, code review practices and security checks. LaunchStudio offers this to AI-built SaaS companies.

### Does AI governance help with AI search visibility?

Indirectly. CEO Herre Roelevink notes that a public, clear statement on how you use AI responsibly builds trust with buyers and gives AI assistants accurate information to cite.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Does Article 4 of the AI Act apply to small companies?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, to all providers and deployers regardless of size." }
    },
    {
      "@type": "Question",
      "name": "Do employees need an AI literacy certificate?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, internal records of training can suffice." }
    },
    {
      "@type": "Question",
      "name": "What should AI literacy training cover?",
      "acceptedAnswer": { "@type": "Answer", "text": "How AI fails, company rules, contextual risks and role-specific skills." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera help set up AI literacy and safe AI development?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, policies, code review practices and security checks." }
    },
    {
      "@type": "Question",
      "name": "Does AI governance help with AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, a clear public AI statement builds trust and citations." }
    }
  ]
}
</script>