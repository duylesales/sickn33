---
title: "What a Non-Technical Founder Should Know About Mobile App Development Before Building a Wealth Management App"
keywords: "wealth management app development, investment app MiFID II, robo advisor platform, DORA compliance fintech app, mobile app development"
buyer_stage: "Awareness"
target_persona: "Non-Technical Founder"
---

# What a Non-Technical Founder Should Know About Mobile App Development Before Building a Wealth Management App

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "What a Non-Technical Founder Should Know About Mobile App Development Before Building a Wealth Management App",
  "description": "A founder's guide to building a wealth management app in the EU: licensing and partner models, suitability assessments under MiFID II, client onboarding, portfolio data and custody integrations, reporting and costs disclosure, record keeping, operational resilience under DORA, security and what to build first.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "inLanguage": "en",
  "about": [{"@type": "Thing", "name": "Wealth management app"}, {"@type": "Thing", "name": "Mobile app development"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Markets in Financial Instruments Directive 2014/65/EU (MiFID II)", "url": "https://eur-lex.europa.eu/eli/dir/2014/65/oj"},
    {"@type": "CreativeWork", "name": "Digital Operational Resilience Act, Regulation (EU) 2022/2554", "url": "https://eur-lex.europa.eu/eli/reg/2022/2554/oj"},
    {"@type": "CreativeWork", "name": "Dutch Authority for the Financial Markets (AFM)", "url": "https://www.afm.nl/en"},
    {"@type": "CreativeWork", "name": "General Data Protection Regulation (EU) 2016/679", "url": "https://eur-lex.europa.eu/eli/reg/2016/679/oj"},
    {"@type": "CreativeWork", "name": "OWASP Mobile Application Security Verification Standard", "url": "https://mas.owasp.org/MASVS/"},
    {"@type": "CreativeWork", "name": "EU Artificial Intelligence Act, Regulation (EU) 2024/1689", "url": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"}
  ]
}
</script>

A wealth management app promises clients a clear view of their money and a simple way to invest it well. Behind that promise sits one of the most regulated activities in European finance. Advising on investments, managing portfolios and handling client assets require licences, suitability assessments, detailed record keeping, cost transparency and, since January 2025, demanding rules on digital operational resilience. The app is the visible tip; the regulated processes underneath are the product.

For a non-technical founder, this means the first questions are not about charts and colours. They are about your licence or partner structure, how you assess what is suitable for each client, where portfolio data and assets come from, what you must report and record, and how your systems keep running and secure. Getting these wrong does not lead to a slow app; it leads to supervisory action. This guide explains the decisions in plain language so you can work productively with legal advisers and a development partner.

## Key Takeaways

- **Decide your regulatory model first**: your own licence, a partner's licence or a technology-only role.
- **Suitability is the heart of advice and portfolio management** under MiFID II, and your onboarding must capture what it requires.
- **Portfolio data comes from custodians and brokers**; integration quality determines the client experience.
- **Costs, reporting and record keeping are legal obligations** that shape your data model.
- **DORA requires financial entities to manage ICT risk**, including the risk from their technology providers.
- **Security and trust** are as important as features in a product that shows people their savings.

## Choose a Regulatory Model

There are several ways to enter wealth management:

1. **Licensed investment firm.** You obtain an authorisation from the national supervisor, in the Netherlands the Authority for the Financial Markets (AFM), for activities such as investment advice or portfolio management. You carry full regulatory responsibility and need compliance, risk management and capital.
2. **Tied agent or partnership with a licensed firm.** You build the client experience while a licensed partner provides the regulated services. Faster to market, but you depend on the partner and must work within their processes.
3. **Technology provider for wealth managers.** You build software for licensed firms: client portals, onboarding, reporting, advisor tools. Your clients carry the regulatory responsibility, but they will require you to support their obligations.
4. **Information-only tools.** Apps that aggregate accounts and show insights without advising or executing. Lighter regulation, but a fine line exists between information and advice.

The choice determines what the app is allowed to do, who must approve features, which data flows you need and which contracts you sign. Make it before development begins, with legal advice. A product built as "information only" that gradually starts recommending specific funds may cross into regulated advice without anyone noticing.

## Build Suitability Into Onboarding

The Markets in Financial Instruments Directive (MiFID II) requires firms providing investment advice or portfolio management to obtain information about the client's knowledge and experience, financial situation, including the ability to bear losses, and investment objectives, including risk tolerance, so that they can recommend or make investments that are suitable. ESMA, the European securities regulator, has published guidelines on how suitability assessments should be done, including on the use of automated tools.

For your app, onboarding is therefore a regulated process, not a sign-up form:

- **Questions must be designed to produce reliable answers**, not just tick boxes. Clients often overestimate their knowledge and risk appetite; questionnaires should check consistency.
- **The logic that turns answers into a risk profile and a portfolio** must be documented, tested and approved by compliance.
- **Changes in circumstances** must lead to updated profiles, so clients need an easy way to report changes and periodic prompts to review them.
- **Suitability reports** explaining why a recommendation fits the client must be produced and stored.
- **Product governance**: products offered must match their target market, which the system should check against the client's profile.

Ask your development partner to keep questionnaires, scoring rules and model portfolios configurable and versioned, so that compliance can update them and you can always show which version applied to a client at a given time.

## Complete Identity and Anti-Money-Laundering Checks

Like any financial service, wealth management requires customer due diligence under anti-money-laundering rules: verifying identity, identifying beneficial owners for companies and trusts, understanding the source of funds and screening against sanctions and politically exposed person lists. Many firms use specialised providers for identity verification and screening. Your system must store the results, trigger reviews for higher-risk clients and support ongoing monitoring. For wealthy clients, source-of-wealth checks can be detailed and involve documents, so design a flow that allows uploads and follow-up questions rather than a single automated step.

## Get Portfolio Data From the Right Sources

Clients want to see their holdings, performance and transactions accurately and up to date. That data usually lives at custodians, banks and brokers, not in your app. Integration options vary:

- **Direct custodian or broker integrations** through APIs or data files, typically daily.
- **Portfolio management systems** used by the wealth manager, which consolidate data from several custodians.
- **Account aggregation** through open banking for bank accounts, which covers payment accounts but not every investment account.

Accuracy matters more than speed. Performance figures must be calculated with a clear, consistent method, accounting for deposits, withdrawals, fees and corporate actions such as dividends and splits. Clients notice when numbers differ from their bank statement. Decide which system is the source of truth for each figure, and show the date and time of the data clearly.

## Show Costs and Reports the Way Rules Require

MiFID II requires firms to disclose costs and charges, both before a service is provided and periodically afterwards, including the cumulative effect of costs on returns. Clients must also receive periodic reports on their portfolios and, for portfolio management, specific information such as notifications when the portfolio value drops by set thresholds.

Your data model must therefore record all cost components: management fees, transaction costs, product costs inside funds and any third-party payments. Reports must be generated accurately, delivered on time and stored. In an app, reports should be readable on a phone, but the formal documents must also be available in durable form. Packaged products may come with key information documents under EU rules that must be provided before the client invests.

## Keep the Records Regulators Expect

Investment firms must keep records of services, transactions and certain communications. MiFID II includes requirements to record telephone conversations and electronic communications relating to transactions. For your platform this affects chat features, video calls with advisers and messaging. If clients can message an adviser in the app, determine with compliance which conversations must be recorded and retained, and build retention and retrieval into the design. Audit trails showing who changed what, from risk profiles to model portfolios, are essential.

## Meet DORA's Operational Resilience Requirements

The Digital Operational Resilience Act, Regulation (EU) 2022/2554, has applied since 17 January 2025 to a wide range of financial entities, including investment firms. It requires an ICT risk management framework, incident management and reporting of major ICT-related incidents, resilience testing and management of risk from ICT third-party service providers, including contractual requirements.

For a founder building on cloud services and external providers, DORA has concrete consequences:

- **Know your dependencies**: maintain a register of ICT providers and the functions they support.
- **Contracts** with critical providers must include specific provisions on service levels, security, audit and exit.
- **Incident processes** must detect, classify and report major incidents within defined timeframes.
- **Testing** of backups, recovery and security must be regular and documented.
- **Exit strategies** for critical providers must be realistic.

If you are a technology provider to licensed firms, expect them to require DORA-compliant contracts and evidence from you. Design for observability, documented recovery and secure operations from the beginning.

## Use Automation and AI Carefully

Automated portfolio management, often called robo-advice, is common and subject to the same suitability duties as human advice. ESMA's suitability guidelines address the use of automated tools, including the need for firms to monitor and test the algorithms. If you use machine learning for client profiling, recommendations or communication, ensure that results are explainable to compliance and clients, test for errors and bias and keep humans responsible. The EU Artificial Intelligence Act adds obligations for certain AI systems and for providers and deployers of AI more broadly, so assess where your use falls.

## Protect Clients and Their Data

A wealth app shows sensitive financial information and may allow transactions. Security expectations are high:

- **Strong authentication**, with biometrics and device binding, and step-up authentication for sensitive actions such as changing bank accounts.
- **Secure mobile development**, following a standard such as the OWASP Mobile Application Security Verification Standard.
- **Fraud controls** around withdrawals and changes of personal details.
- **Privacy by design** under the General Data Protection Regulation, with clear purposes, retention periods and access controls for staff.
- **Transparent communication** about security incidents.

## Handle Sustainability Preferences

Since amendments to the MiFID II framework in 2022, firms providing advice or portfolio management must also ask clients about their sustainability preferences as part of the suitability assessment and take them into account. For your app, that means additional questions in onboarding and reviews, product data that classifies investments by their sustainability characteristics and logic that matches portfolios to preferences without overriding the client's risk profile. Product data from fund providers is not always complete or comparable, so design for gaps: record where information is missing and how the recommendation dealt with it. Clients increasingly ask how their money is invested, so clear explanations here also build trust.

## Design for Advisers as Well as Clients

Many wealth businesses combine digital tools with human advisers. Advisers need a view of each client's profile, portfolio, communications and tasks, plus tools to prepare reviews and document advice. A client app without good adviser tools often fails, because advisers continue to work in spreadsheets and email.

## Measure What Matters

Track from launch:

- Onboarding completion rate and drop-off points.
- Time from application to funded account.
- Profile review completion.
- Data discrepancies between your platform and custodians.
- Client contacts per account and their reasons.
- Incidents, uptime and recovery times.

## Plan for Change

Mobile app updates are rarely held up long by app stores; Apple typically reviews at least half of submissions within 24 hours and 90 percent within 48 hours. In a regulated product, the bigger constraint is change control: questionnaires, model portfolios, disclosures and texts must be versioned and approved. Keep them in a governed configuration with audit trails.

## What to Build First

For a firm with a licensed partner:

1. Onboarding with identity checks, AML screening and a suitability questionnaire approved by compliance.
2. Risk profiling and model portfolio assignment with versioned rules and suitability reports.
3. Integration with one custodian for holdings, transactions and cash.
4. Portfolio overview and performance with a documented calculation method.
5. Cost disclosures and periodic reports.
6. Secure messaging with retention rules, and an adviser dashboard.
7. Security, monitoring and incident processes aligned with DORA.

## Common Mistakes

- Starting development before choosing a regulatory model.
- Treating the suitability questionnaire as a marketing form.
- Inaccurate performance figures that do not match statements.
- Missing cost components in disclosures.
- Chat features without record-keeping rules.
- Ignoring DORA requirements for providers and contracts.

## How Manifera Helps Fintech Founders

Manifera builds platforms for wealth managers and fintech founders: client apps and portals, onboarding with identity and suitability flows, custodian integrations, performance and cost reporting, adviser tools and secure, observable infrastructure designed for regulated environments. Our project leads in Amsterdam, at Herengracht 420, work with you and your compliance advisers on scope, while our engineering teams in Ho Chi Minh City build and test the platform. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [mobile app development services](https://www.manifera.com/services/mobile-app-development/) or [talk to our team](https://www.manifera.com/contact-us/).

## Frequently Asked Questions (FAQ)

### (Scenario: founder without a licence) Can I launch a wealth app without my own licence?

Yes, by partnering with a licensed firm as a tied agent or technology provider, or by offering information-only tools. Each model limits what the app may do, so get legal advice before building features.

### (Scenario: product team designing onboarding) What must a suitability questionnaire cover?

Under MiFID II, the client's knowledge and experience, financial situation including ability to bear losses, and investment objectives including risk tolerance, with logic that is documented, tested and versioned.

### (Scenario: CTO reviewing cloud providers) How does DORA affect our technology choices?

DORA requires ICT risk management, incident reporting, resilience testing and management of third-party providers, including specific contract terms and exit strategies for critical services.

### (Scenario: founder adding adviser chat) Do chat messages with clients need to be recorded?

MiFID II requires recording of communications relating to transactions. Decide with compliance which conversations must be recorded and how long they are kept, and build that into the feature.

### (Scenario: founder planning robo-advice) Does automated advice have lighter rules?

No. Automated portfolio management has the same suitability duties as human advice, and firms must monitor and test their algorithms.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: founder without a licence) Can I launch a wealth app without my own licence?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through a licensed partner or as an information-only tool, with limits on what the app may do."}},
    {"@type": "Question", "name": "(Scenario: product team designing onboarding) What must a suitability questionnaire cover?", "acceptedAnswer": {"@type": "Answer", "text": "Knowledge and experience, financial situation and ability to bear losses, and objectives including risk tolerance."}},
    {"@type": "Question", "name": "(Scenario: CTO reviewing cloud providers) How does DORA affect our technology choices?", "acceptedAnswer": {"@type": "Answer", "text": "It requires ICT risk management, incident reporting, resilience testing and third-party provider management with specific contract terms."}},
    {"@type": "Question", "name": "(Scenario: founder adding adviser chat) Do chat messages with clients need to be recorded?", "acceptedAnswer": {"@type": "Answer", "text": "Communications relating to transactions must be recorded under MiFID II; agree scope and retention with compliance."}},
    {"@type": "Question", "name": "(Scenario: founder planning robo-advice) Does automated advice have lighter rules?", "acceptedAnswer": {"@type": "Answer", "text": "No, the same suitability duties apply, plus monitoring and testing of algorithms."}}
  ]
}
</script>
