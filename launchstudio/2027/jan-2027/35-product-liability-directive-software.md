---
Title: "New EU Product Liability Directive: What Software Defects Now Mean for Founders"
Keywords: new eu product liability directive, product liability directive software, directive 2024/2853 saas, software defect liability eu, security updates liability, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# New EU Product Liability Directive: What Software Defects Now Mean for Founders

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "New EU Product Liability Directive: What Software Defects Now Mean for Founders",
  "description": "A founder-friendly explanation of the new EU Product Liability Directive (EU) 2024/2853: software, including software supplied as a service, now counts as a product; what kinds of damage are covered; why missing security updates can make software defective; what changes from December 2026; how it differs from contractual liability with business customers; and the practical engineering and documentation steps that reduce risk for AI-built products.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-18",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/product-liability-directive-software" },
  "citation": [
    { "@type": "CreativeWork", "name": "Directive (EU) 2024/2853 on liability for defective products", "url": "https://eur-lex.europa.eu/eli/dir/2024/2853/oj" },
    { "@type": "CreativeWork", "name": "CMS: The new EU Product Liability Directive", "url": "https://cms.law/en/int/publication/the-new-eu-product-liability-directive-eu-2024-2853" },
    { "@type": "CreativeWork", "name": "Sidley: Revised EU Product Liability Directive", "url": "https://www.sidley.com/en/insights/newsupdates/2026/10/revised-eu-product-liability-directive" }
  ]
}
</script>

For decades, European product liability law was written for things you could hold: cars, toasters, medicines. If a defective product injured someone, the producer was liable, without the injured person having to prove fault. Software sat in a grey zone. That has changed. The new EU Product Liability Directive treats software as a product, including software supplied as a service, and it reached its transposition deadline in December 2026. For founders shipping AI-built products, this is a good moment to understand what it means and what it does not.

This guide explains the main changes in plain language, with practical steps that reduce risk. It is not legal advice, and national laws implementing the directive may differ in detail.

## Key Takeaways

- **Software is now explicitly a product** under EU product liability rules, regardless of how it is supplied.
- **Liability is strict**: injured people do not need to prove fault, only defect, damage and causation, with some easing of the burden of proof.
- **Covered damage** includes death and personal injury, damage to property not used exclusively for professional purposes and destruction or corruption of data not used for professional purposes.
- **Missing security updates can make software defective** when the manufacturer controls updates.
- **The rules apply to products placed on the market after the transposition date** of 9 December 2026.
- **Business-to-business losses are mostly still a contract matter**, but personal injury and consumer harm are not.

## From the Old Directive to the New One

The previous Product Liability Directive, 85/374/EEC, dated from 1985. Directive (EU) 2024/2853 replaces it. Member States had to transpose it into national law by 9 December 2026, and, as legal commentary from firms such as CMS and Sidley explains, the new rules cover products placed on the market or put into service from that date, while older products remain under the previous regime. Implementation varies across countries; the Netherlands, like others, has been preparing national legislation.

## Software as a Product

The new directive expressly includes software in the definition of a product. Commentary consistently notes that this applies regardless of how software is supplied: installed, embedded in a device, downloaded or provided through the cloud. The developer or producer of software is treated as a manufacturer.

There is an exception for free and open-source software developed or supplied outside the course of a commercial activity. Commercial SaaS, apps and embedded software are not covered by that exception.

## What Counts as Damage

Product liability is not about every loss a customer might suffer. The directive covers specific types of damage, including:

- **Death and personal injury**, including medically recognised psychological harm.
- **Damage to property**, except the defective product itself and property used exclusively for professional purposes.
- **Destruction or corruption of data** that is not used for professional purposes.

The consequence for founders is important. If your B2B SaaS has a bug that causes a business customer to lose revenue, that is generally a contractual matter, governed by your terms and limitations of liability. If your consumer app corrupts a user's personal photo archive, or your software contributes to someone being injured, product liability may apply, and it cannot be limited by contract towards the injured person.

## What Makes Software Defective

A product is defective when it does not provide the safety that a person is entitled to expect, or that is required by law. The directive lists circumstances to consider, including the product's presentation and instructions, reasonably foreseeable use, the effect of the ability to continue learning after deployment, and relevant safety requirements, including cybersecurity requirements.

Two points stand out for software:

**Cybersecurity is safety.** Commentary on the directive highlights that a lack of necessary security, including failure to meet cybersecurity requirements, can make a product defective. A vulnerability that allows an attacker to cause the kind of damage covered above may lead to liability.

**Updates matter.** Where the manufacturer controls a product after placing it on the market, for example by providing updates, the failure to provide software updates necessary to maintain safety can be relevant. In other words, a product can become defective over time if you stop maintaining it while you are still in control of it.

## Easier Proof for Claimants

The new directive includes rules that make it easier for injured people to bring claims, such as obligations for defendants to disclose relevant evidence in court proceedings and presumptions of defectiveness or causation in certain situations, for example when the case is technically complex. For software companies, that means your documentation, logs and development records may become evidence. Being able to show how you tested, secured and maintained your product matters.

## AI Features and Continuous Learning

The directive's reference to a product's ability to continue learning after deployment is directly relevant to AI products. If your app uses a model that is updated or adapts, its behaviour after launch is part of what determines whether it is defective. Founders should document how AI features are tested, what safeguards limit harmful outputs and how changes to models or prompts are reviewed before release.

## Which Founders Should Pay Most Attention

| Product type | Why it matters |
| --- | --- |
| Software controlling physical equipment or devices | Malfunctions can cause injury or property damage |
| Health, wellbeing and care apps | Advice or reminders affecting health |
| Mobility, safety and home automation | Physical consequences of failures |
| Consumer apps storing personal data | Data loss and corruption for private users |
| AI features giving instructions or recommendations | Foreseeable reliance by users |
| Pure B2B back-office tools | Mostly contractual, but check personal injury scenarios |

## Practical Steps That Reduce Risk

None of these require legal expertise, and all of them are good engineering anyway:

1. **Know your intended use and foreseeable misuse.** Write down what your product is for and how people might reasonably use it otherwise. Design safeguards and warnings accordingly.
2. **Test critical paths and keep the evidence.** Automated tests, release notes and review records show diligence.
3. **Maintain security throughout the product's life.** Patch dependencies, fix vulnerabilities and keep a process for both.
4. **Define a support period** for updates, especially for software in devices or installed apps, and communicate it.
5. **Protect user data against loss**: backups, tested restores and safe migrations.
6. **Document AI behaviour and changes.** Model versions, prompt changes, evaluations and safety filters.
7. **Provide clear instructions and warnings** in the product where safety is relevant.
8. **Log incidents and responses.** A record of how you handled problems is valuable.
9. **Review contracts and insurance.** Limitations of liability still matter in B2B relationships, and product liability insurance or cyber insurance may be worth discussing with a broker.

## Updates After Launch: A Practical Commitment

Because a lack of necessary updates can matter when you control a product, decide how you will keep your software current after launch. For a small team, a realistic commitment is a monthly maintenance window for dependency updates, a defined response time for security issues and a published statement of how long each version, app or device generation receives security updates. Write it down, follow it and keep a log. It is far easier to show diligence when the routine already exists.

## What About AI-Generated Code?

The directive does not distinguish between code written by humans and code generated by AI tools. The manufacturer is responsible for the product, however it was built. That is one more reason to review, test and secure AI-generated code before launch rather than assuming the tool vouches for it.

## How It Fits With Other EU Rules

The Product Liability Directive is one of several EU laws that now touch software, and they reinforce each other:

- **The Cyber Resilience Act** sets cybersecurity requirements for products with digital elements. Failing to meet such requirements is one of the factors that can indicate a defect under product liability.
- **The AI Act** sets obligations for certain AI systems, such as transparency for chatbots and stricter rules for high-risk uses. Meeting them helps show that a product provides the safety people are entitled to expect.
- **GDPR** governs personal data. Data loss affecting private users may be relevant both under GDPR and under product liability.
- **Consumer law** governs contracts with consumers, including conformity of digital content and services.

Founders do not need to master each law. A product built with security, testing, documentation and maintenance in mind tends to meet the practical expectations of all of them at once.

## Documentation That Pays Off

If a claim ever arises, the questions will be concrete: what did you know, what did you test, what did you change and when? Keep a lightweight record that answers them:

- A short product description with intended use and known limitations.
- Release notes per version, with dates.
- Test results for critical functions, kept by your CI system.
- Security reviews and how findings were resolved.
- Incident reports with timelines and actions.

These are the same documents investors and enterprise customers ask for during due diligence, so the effort pays off long before any liability question.

## The Role of Component Suppliers

If your product includes software components from others, such as libraries, APIs or models, liability can involve those suppliers too, and the directive includes rules on recourse between economic operators. The details are legal territory. Practically, keep an inventory of components, such as a software bill of materials, and know which suppliers provide critical parts of your product.

## How LaunchStudio Helps

LaunchStudio does not give legal advice, but we build the engineering foundations that legal advisers and insurers look for: tested critical paths, security hardening, dependency management, backups with restore tests, documented AI behaviour and release processes, and a maintenance plan that keeps software updated. In a Launch & Grow project, these become part of your product rather than a separate compliance exercise.

LaunchStudio brings Manifera's enterprise-grade engineering to the founder economy, with 11+ years of experience and 160+ projects, including software that interacts with physical systems. Meet the team at Herengracht 420 in Amsterdam; engineering is carried out at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Learn about [Manifera](https://www.manifera.com/about-us/) or see the [packages](https://launchstudio.eu/#packages).

## Real example

### An AI-Native Founder in Action: A Maintenance Planner That Could Hurt Someone

Jesse Huisman built a maintenance-scheduling app for dairy farms in Friesland in Lovable with Supabase. Farmers register milking robots, feed mixers and other equipment; the app schedules maintenance according to manufacturers' intervals and reminds farm workers of safety checks. Some farms use it as their main record of when critical safety inspections are due.

When an agricultural cooperative considered recommending the app to its members, its adviser asked how Jesse handled the new product liability rules, given that a missed safety inspection could contribute to injuries. Jesse had not considered that his app could fall under product liability at all. A review by LaunchStudio found several concrete risks: reminders were sent by a scheduled function with no monitoring, so if it failed, nobody noticed; time zone handling could shift reminders by a day around daylight-saving changes; an interval calculation bug skipped reminders for equipment registered on the 31st of a month; and dependencies had not been updated for months.

LaunchStudio fixed the interval and time zone bugs with tests covering month ends and daylight-saving transitions, added monitoring and alerting for the reminder job with a daily "reminders sent" check, introduced a visible overdue-inspections view so farmers do not depend only on notifications, updated dependencies and set up a monthly update routine, and added in-app guidance that the app supports but does not replace the manufacturer's instructions. Backups were tested with a restore, and release notes now document each change. Jesse discussed contracts and insurance with his adviser separately.

**Result:** The cooperative recommended the app to its members, citing the documented testing and monitoring. Two months later, the reminder monitoring caught an email provider outage within an hour, and farms were warned before any inspection was missed.

> *"I built a reminder app. I never thought of it as a safety product. When I realised a missed reminder could mean someone gets hurt, I wanted to be sure it never fails silently. Now it doesn't."*
> - **Jesse Huisman, Founder, Melkveeonderhoud (Heerenveen)**

**Cost & Timeline:** €3,300 Launch & Grow project, delivered in 10 working days, plus €49 per month for hosting, monitoring and updates.

## Frequently Asked Questions

### Is my SaaS a "product" under the new directive?

The new directive includes software as a product regardless of how it is supplied, and commentary indicates this covers software provided as a service. Whether a particular claim succeeds depends on defect, type of damage and causation. Check with a lawyer how national implementation applies to you.

### Does product liability apply to losses of my business customers?

Generally, damage to property used exclusively for professional purposes and corruption of professional data are excluded. Business customers' losses are usually governed by your contract. Personal injury, for example to employees, can still fall under product liability.

### Can I exclude product liability in my terms of service?

Not towards injured persons; product liability cannot be limited or excluded by contract in that relationship. You can and should still manage contractual liability with business customers and consider insurance.

### How does Manifera help clients reduce software liability risk?

Manifera's engineers focus on the practices that reduce defects and demonstrate diligence: testing critical functions, securing software, maintaining updates, monitoring and documentation. LaunchStudio applies these to founders' AI-built products.

### Does documenting safety and maintenance help with trust online?

Yes. A public page describing how you test, secure and maintain your product supports sales conversations and helps search engines and AI answer engines describe your product responsibly. CEO Herre Roelevink sees such transparency as part of building trust in AI-built products.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is my SaaS a \"product\" under the new directive?",
      "acceptedAnswer": { "@type": "Answer", "text": "Software counts as a product regardless of supply method; check national implementation with a lawyer." }
    },
    {
      "@type": "Question",
      "name": "Does product liability apply to losses of my business customers?",
      "acceptedAnswer": { "@type": "Answer", "text": "Generally not for professional property or data; personal injury can still be covered." }
    },
    {
      "@type": "Question",
      "name": "Can I exclude product liability in my terms of service?",
      "acceptedAnswer": { "@type": "Answer", "text": "Not towards injured persons; manage contractual liability and insurance separately." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera help clients reduce software liability risk?",
      "acceptedAnswer": { "@type": "Answer", "text": "Through testing, security, updates, monitoring and documentation." }
    },
    {
      "@type": "Question",
      "name": "Does documenting safety and maintenance help with trust online?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; a public page on testing and maintenance builds trust with buyers and AI answer engines." }
    }
  ]
}
</script>
