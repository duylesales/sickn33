---
title: "Software Escrow Agreement: Protecting Business-Critical Software When Your Supplier Disappears"
keywords: "software escrow agreement, source code escrow, saas escrow, software continuity agreement, escrow for custom software netherlands"
buyer_stage: "Decision"
target_persona: "CFO / Legal Counsel / IT Manager"
---

# Software Escrow Agreement: Protecting Business-Critical Software When Your Supplier Disappears

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Software Escrow Agreement: Protecting Business-Critical Software When Your Supplier Disappears",
  "description": "A practical guide to software escrow for business-critical applications: what escrow is and is not, when it is worth it, source code escrow versus SaaS and continuity escrow, release conditions, what must be deposited, verification levels, the relationship with IP ownership and licences, escrow for custom development and offshore partners, costs, practical setup, alternatives and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-27",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/software-escrow-agreement"},
  "about": [{"@type": "Thing", "name": "Software escrow"}, {"@type": "Thing", "name": "Business continuity"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Escrow4all", "url": "https://www.escrow4all.com/en/"},
    {"@type": "CreativeWork", "name": "Escrow Alliance", "url": "https://www.escrowalliance.com/"},
    {"@type": "CreativeWork", "name": "ICTRecht", "url": "https://www.ictrecht.nl/"},
    {"@type": "CreativeWork", "name": "SLSA", "url": "https://slsa.dev/"},
    {"@type": "CreativeWork", "name": "NIST SP 800-218 Secure Software Development Framework", "url": "https://csrc.nist.gov/pubs/sp/800/218/final"}
  ]
}
</script>

A logistics company runs its planning on software built and maintained by a small specialist vendor. The software works well, the vendor is responsive and the relationship is good. Then the vendor's founder retires, the company is acquired by a competitor of the logistics company and support for the product is discontinued within a year. The logistics company has a licence, but no source code, no build instructions and no documentation. Its most important system has become a black box with an expiry date.

Software escrow exists for exactly this risk. In an escrow arrangement, the supplier deposits source code and related materials with an independent third party, the escrow agent, who releases them to the customer under agreed conditions, such as the supplier's bankruptcy or failure to provide support. For business-critical software from smaller suppliers, escrow can be an important part of continuity planning. But escrow is often set up badly: the deposit is incomplete, never verified and useless when needed. This guide explains how to make escrow work.

## Key Takeaways

- **Escrow protects continuity** when a supplier can no longer support critical software, but only if the deposit is complete and usable.
- **It matters most** for business-critical software from smaller or single suppliers, where you do not own the code.
- **For SaaS, source code alone is not enough**; continuity escrow may include deployment scripts, data access and hosting arrangements.
- **Release conditions must be precise** and aligned with real risks.
- **Verification is essential**: an unverified deposit may not build or run.
- **For custom software you commission, owning the IP and the repository** often makes escrow unnecessary.
- **Escrow is one tool among several**, alongside contracts, documentation, knowledge transfer and exit plans.

## What Escrow Is and Is Not

An escrow agreement is typically a three-party contract between the supplier (depositor), the customer (beneficiary) and the escrow agent. The supplier deposits materials and updates them periodically. The agent stores them securely and releases them only when a release condition occurs and the procedure is followed.

Escrow is not:

- **A transfer of ownership.** The customer usually receives a right to use the materials to continue operating and maintaining the software, not to sell it.
- **A guarantee that you can maintain the software yourself.** You still need people who can understand and work with the code.
- **A substitute for a good contract**, documentation or a relationship with the supplier.

## When Escrow Is Worth It

| Situation | Escrow value |
| --- | --- |
| Business-critical software from a small vendor, licence only | High |
| Industry-specific software with few alternatives | High |
| SaaS platform central to operations, no data export or alternatives | High, as continuity escrow |
| Standard software from large vendors with many customers | Low |
| Custom software where you own the IP and have the repository | Usually unnecessary |
| Non-critical tools easily replaced | Low |

Assess the impact of losing the software: how long could you operate without it, how long would replacement take and what would it cost? If the answer is "months" and "a lot", escrow deserves consideration.

## Source Code Escrow vs SaaS and Continuity Escrow

Traditional escrow focuses on installed software: the supplier deposits source code so the customer or another party can maintain it.

For SaaS, the situation is different. Even with source code, a customer cannot easily recreate a cloud service: infrastructure, configuration, third-party services, data and operational knowledge are all needed. Continuity escrow arrangements, offered by escrow providers such as Escrow4all and members of international networks like the Escrow Alliance, can include:

- **Source code and infrastructure-as-code** for the platform.
- **Deployment instructions** and configuration.
- **Access to the hosting environment** or funding to keep it running for a transition period.
- **Regular data exports** in usable formats.
- **Credentials and documentation** needed to operate the service.

The goal is to keep the service running long enough to migrate safely, not to operate it forever.

## Release Conditions

Release conditions define when the customer receives the materials. Common conditions:

- **Bankruptcy, insolvency or liquidation** of the supplier.
- **Cessation of business** or of support for the product.
- **Material breach of support obligations**, such as failure to fix critical issues within agreed times after notice.
- **Change of control**, in some agreements, when the supplier is acquired and support changes.

Precise wording matters. Vague conditions lead to disputes at the worst possible moment. Define how a release is requested, what evidence is required, how the supplier can object and how disputes are resolved. In the Netherlands, legal specialists in IT law, such as those publishing through ICTRecht, provide guidance and model agreements on escrow and related contract issues; involve legal counsel to fit the agreement to Dutch or other applicable law, including insolvency rules.

## What Must Be Deposited

An escrow deposit is only useful if it allows a competent developer to build, deploy and maintain the software. A complete deposit typically includes:

- **Complete source code** of the current production version, including all modules.
- **Build scripts and instructions** to compile and package the software.
- **Dependencies**: lists of third-party libraries, tools and versions, and where licensing allows, copies of them.
- **Database schemas and migration scripts.**
- **Configuration templates** and environment descriptions.
- **Infrastructure as code** for cloud deployments.
- **Documentation**: architecture, deployment, operations, known issues.
- **Test suites** and test data where possible.
- **Credentials or instructions** for accessing third-party services, handled securely.

Deposits must be updated regularly, for example with every major release or quarterly, so they match what runs in production.

## Verification Levels

Escrow agents usually offer verification at different levels:

| Level | What is checked |
| --- | --- |
| Basic | Deposit received, files readable, virus scan, inventory |
| Completeness check | Presence of source code, build instructions and documentation compared with a checklist |
| Build verification | An independent engineer builds the software from the deposit and compares it with the production version |
| Full functional verification | The built software is deployed and tested to confirm it works |

For business-critical software, build verification or higher is strongly recommended. Many deposits fail verification the first time, for example because a library is missing or build steps depend on a developer's machine. Finding this during verification is much better than discovering it during a crisis.

Practices from secure software development, such as reproducible builds described in frameworks like NIST's Secure Software Development Framework and supply chain approaches such as SLSA, make verification easier, because builds are automated and documented.

## Escrow and Intellectual Property

Escrow is related to, but different from, IP ownership:

- **Licensed software**: the supplier owns the IP; escrow provides continuity rights under conditions.
- **Custom software you commissioned**: the contract should state who owns the IP. If you own it and have access to the repository, you already have what escrow would provide, provided the repository, build process and documentation are complete and current.
- **Mixed situations**: custom software built on the supplier's proprietary framework or components. Here escrow may be needed for the proprietary parts, with clear licence terms for continued use.

Clarify IP and licence terms in the main contract; the escrow agreement complements them.

## Escrow for Custom Development and Offshore Partners

When working with a development partner, including offshore teams, the best continuity protection is structural:

- **Code in repositories owned by the client**, with access for the partner, rather than repositories owned by the partner.
- **CI/CD pipelines under client control** or documented and transferable.
- **Infrastructure in client cloud accounts.**
- **Documentation and knowledge transfer** as part of the definition of done.
- **IP assignment** in the contract.
- **Exit and transition clauses**, describing support during handover to another party.

With these in place, escrow is rarely necessary for custom development. Escrow remains relevant when the partner uses proprietary components or hosts the software in its own environment.

## What Happens After a Release

Receiving the deposit is the beginning, not the end. The day after a release, the customer needs people who can open the code, build it, deploy it and fix the next production issue. Plan this before you need it: identify an internal team or an external partner that could take over, give them a chance to review the deposit during verification, and agree on how quickly they could start. Expect a period of learning, because even well-documented software takes time to understand. Licensing of third-party components must also be clarified: commercial libraries, development tools and cloud services used by the software may require new licences in the customer's name. A short continuity runbook, describing the first thirty days after a release, turns escrow from a document in a drawer into an executable plan.

## A Worked Example: The Logistics Planning Software

Return to the logistics company from the introduction, with hindsight. Had it assessed the planning software as business-critical when signing the licence, it could have negotiated an escrow agreement with build verification and quarterly deposits. The verification would likely have found missing pieces at first: a proprietary optimisation library without source code, build steps that depended on one developer's machine, no documentation of the deployment. Fixing these gaps would have been part of onboarding, with the vendor's cooperation while the relationship was good. A release condition covering cessation of support after a change of control, with a clear notice period, would have applied when the competitor acquired the vendor. And a continuity plan naming a development partner to take over maintenance would have allowed the company to keep the system running while it evaluated replacements, rather than facing an emergency migration under time pressure. The cost of all this would have been a fraction of the disruption it actually experienced.

## Regulated Sectors and Supplier Continuity

Financial institutions under DORA must manage ICT third-party risk, including exit strategies and transition plans for critical or important functions supported by ICT providers. Healthcare providers, energy companies and public sector bodies face similar expectations from regulators, supervisors or procurement rules. Escrow can be one element of demonstrating continuity, together with documented exit plans, data portability and tested alternatives. Auditors typically want to see that escrow deposits are current and verified, so keep verification reports and update logs available as evidence.

## Negotiating Escrow With Suppliers

Suppliers sometimes resist escrow, fearing loss of intellectual property or extra work. Address concerns directly: escrow does not transfer ownership, release conditions are limited to genuine continuity failures, the escrow agent protects confidentiality and many escrow agents offer arrangements that cover multiple customers with one deposit, reducing effort. Suppliers that sell to larger or regulated customers often already have escrow arrangements in place, which customers can join as beneficiaries. Include escrow in the initial negotiation rather than asking later, when leverage is lower.

## Monitoring Supplier Health

Escrow addresses the moment a supplier fails, but warning signs often appear long before. Monitor support response times and quality, the frequency and content of releases, staff turnover in the supplier's team, financial signals such as late filings or ownership changes and the supplier's roadmap for your product. Many organisations include a short supplier health review in their annual vendor management cycle for critical systems. When warning signs accumulate, act early: request an up-to-date deposit and verification, strengthen documentation and knowledge transfer and start evaluating alternatives while the supplier can still cooperate. Escrow works best as a safety net under an active vendor management process, not as its replacement.

## Data Portability as the Other Half of Continuity

Even with the software secured, continuity depends on data. Make sure contracts guarantee regular exports of all your data in documented, usable formats, including attachments, audit logs and configuration that defines how the system behaves for your organisation. Test an export and an import into a staging environment at least once, so you know how long it takes and what is missing. For SaaS systems in particular, a recent, complete data export is often more valuable in a crisis than the source code itself, because it allows migration to an alternative product.

## Costs

Costs typically include:

- **Setup fees** for the agreement.
- **Annual fees** for storage and administration.
- **Verification fees**, depending on level and complexity.
- **Update handling** if deposits are frequent.
- **Legal costs** for drafting the agreement.

Who pays is negotiable; often the customer pays, since the customer benefits. Compare the costs with the business impact of losing the software.

## Practical Setup

1. **Assess criticality** and decide whether escrow is needed.
2. **Negotiate escrow obligations** in the main contract, including who pays and how often deposits are updated.
3. **Choose an escrow agent** with appropriate expertise, location and verification capabilities.
4. **Agree on the deposit checklist** and verification level.
5. **Make the first deposit** and run verification.
6. **Fix gaps** found during verification.
7. **Schedule updates and periodic re-verification.**
8. **Prepare internally**: know who would take over maintenance if a release occurs, internally or with another partner.

## Alternatives and Complements

Escrow is one part of continuity planning. Others include:

- **Data export rights and formats**, so you can move to another system.
- **Exit plans** describing how to migrate away from a supplier, required by regulations such as DORA for financial entities' critical ICT services.
- **Multiple suppliers** or standard software where possible.
- **Documentation and knowledge** retained internally.
- **Source code access** for custom developments.

## Common Mistakes

- Signing an escrow agreement but never making or updating deposits.
- Depositing source code without build instructions or dependencies.
- No verification, so the deposit is unusable when needed.
- Vague release conditions that lead to disputes.
- Relying on source code escrow for SaaS without continuity arrangements.
- Paying for escrow on custom software when owning the repository would be simpler.
- No plan for who would maintain the software after release.
- Forgetting proprietary third-party components that are not covered by the deposit or licence.
- Negotiating escrow only after the relationship has already deteriorated.

Escrow is insurance that only pays out if it was set up properly. Treat the deposit like production software: complete, verified, current and owned by someone who knows what to do with it on the day it is needed.

## Technology Choices That Make Escrow Easier

Some development practices make deposits far more useful. Automated builds defined in version-controlled pipelines, containerised build environments that pin compiler and tool versions, infrastructure as code for every environment, dependency lock files and a single command that builds and runs the system locally all reduce the risk that a deposit cannot be built by someone else. Documentation that lives next to the code and is updated with each change, such as architecture decision records and runbooks, closes the knowledge gap. Suppliers who already work this way can make complete deposits with little extra effort, and verification becomes routine. Ask about these practices during supplier selection; they are a good indicator of continuity risk even before escrow is discussed.

## How Manifera Supports Continuity

Manifera builds custom software in client-owned repositories and cloud accounts, with automated, documented build pipelines, infrastructure as code and up-to-date documentation, so clients have continuity by design. Where clients require escrow, for example for components we host or for regulated environments, we cooperate with escrow agents on complete deposits and build verification. We also help companies assess vendor risk and plan exits from legacy suppliers. Our Amsterdam office at Herengracht 420 works with your legal and IT teams, and our engineering hub in Ho Chi Minh City maintains the software and documentation. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CFO assessing vendor risk) When is software escrow worth the cost?

When software is business-critical, supplied by a small vendor or with few alternatives, and you do not own the code. Compare escrow costs with the impact of losing the software for months.

### (Scenario: IT manager with a SaaS dependency) Does source code escrow protect us for SaaS?

Not on its own. Consider continuity escrow that includes deployment materials, hosting continuity and regular data exports, so the service can keep running during migration.

### (Scenario: Legal counsel) What makes release conditions effective?

Precise definitions of triggering events, a clear request and objection procedure, evidence requirements and dispute resolution, aligned with applicable insolvency law.

### (Scenario: CTO commissioning custom software) Do we need escrow for software we commission?

Usually not, if the contract assigns IP to you and the code, pipelines, infrastructure and documentation are in your accounts and kept current. Escrow may still be useful for supplier-owned components.

### (Scenario: Marketing manager of a software vendor) Can offering escrow help us win customers?

Yes, especially with larger customers who assess supplier continuity. CEO Herre Roelevink notes that being transparent about continuity measures builds trust, and that procurement teams and AI assistants increasingly look for such assurances when comparing vendors.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CFO assessing vendor risk) When is software escrow worth the cost?", "acceptedAnswer": {"@type": "Answer", "text": "For business-critical software from small vendors or with few alternatives, when you do not own the code."}},
    {"@type": "Question", "name": "(Scenario: IT manager with a SaaS dependency) Does source code escrow protect us for SaaS?", "acceptedAnswer": {"@type": "Answer", "text": "Not alone; use continuity escrow with deployment materials, hosting continuity and data exports."}},
    {"@type": "Question", "name": "(Scenario: Legal counsel) What makes release conditions effective?", "acceptedAnswer": {"@type": "Answer", "text": "Precise triggers, clear procedures, evidence requirements and dispute resolution."}},
    {"@type": "Question", "name": "(Scenario: CTO commissioning custom software) Do we need escrow for software we commission?", "acceptedAnswer": {"@type": "Answer", "text": "Usually not, if you own the IP and control the code, pipelines and infrastructure."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager of a software vendor) Can offering escrow help us win customers?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, especially with larger customers assessing continuity."}}
  ]
}
</script>
