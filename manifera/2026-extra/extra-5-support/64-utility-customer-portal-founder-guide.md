---
title: "What a Non-Technical Founder Should Know About Mobile App Development Before Building a Utility Customer Portal"
keywords: "utility customer portal development, energy supplier app, smart meter data app, energy billing portal, mobile app development"
buyer_stage: "Awareness"
target_persona: "Non-Technical Founder"
---

# What a Non-Technical Founder Should Know About Mobile App Development Before Building a Utility Customer Portal

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "What a Non-Technical Founder Should Know About Mobile App Development Before Building a Utility Customer Portal",
  "description": "A founder's guide to building a customer portal or app for an energy or water utility: billing and billing information rules, meter readings and smart meter data, advance payments and settlements, dynamic tariffs, switching and moving, payment difficulties and vulnerable customers, integration with billing systems and what to build first.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "inLanguage": "en",
  "about": [{"@type": "Thing", "name": "Utility customer portal"}, {"@type": "Thing", "name": "Mobile app development"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Directive (EU) 2019/944 on common rules for the internal market for electricity", "url": "https://eur-lex.europa.eu/eli/dir/2019/944/oj"},
    {"@type": "CreativeWork", "name": "Netherlands Authority for Consumers and Markets (ACM)", "url": "https://www.acm.nl/en"},
    {"@type": "CreativeWork", "name": "General Data Protection Regulation (EU) 2016/679", "url": "https://eur-lex.europa.eu/eli/reg/2016/679/oj"},
    {"@type": "CreativeWork", "name": "Web Content Accessibility Guidelines 2.2", "url": "https://www.w3.org/TR/WCAG22/"},
    {"@type": "CreativeWork", "name": "OWASP Mobile Application Security Verification Standard", "url": "https://mas.owasp.org/MASVS/"},
    {"@type": "CreativeWork", "name": "Apple App Review", "url": "https://developer.apple.com/distribute/app-review/"}
  ]
}
</script>

Most people think about their energy or water supplier twice a year: when the annual bill arrives and when something goes wrong. Both moments are stressful. The bill is hard to understand, the advance payment suddenly seems too low or too high, a meter reading looks wrong, or a move to a new address leads to double charges. Customer service lines fill up, and every call costs the utility money.

A good customer portal or app changes that. It shows customers what they use and what they pay in a way they understand, lets them fix routine issues themselves and warns them before problems grow. For a non-technical founder, whether you are building for a new energy supplier, a water company or as a software provider to utilities, the hard parts are not the screens. They are the rules on billing and information, the quality of meter data, the integration with billing systems that were never designed for real-time apps, and the handling of customers in payment difficulty. This guide explains those parts.

## Key Takeaways

- **Billing information is regulated.** EU electricity rules set minimum requirements for bills and billing information.
- **Meter data quality determines trust.** Estimated readings, missing data and corrections must be explained.
- **Advance payments and annual settlements** are the main source of surprises; the portal should prevent them.
- **Dynamic and time-of-use tariffs** require detailed consumption and price data.
- **Moving, switching and contract changes** are high-volume processes that benefit most from self-service.
- **Customers in payment difficulty** need early warnings and help, within national rules that limit disconnection.

## Know the Rules on Bills and Billing Information

For electricity, Directive (EU) 2019/944 on common rules for the internal market for electricity sets requirements for bills and billing information. It requires that bills and billing information be accurate, easy to understand, clear, concise, user-friendly and presented in a way that facilitates comparison, and Annex I lists minimum content, such as the price to be paid, consumption, contract details, information on switching and contact details for dispute resolution. It also requires that billing information be available at certain minimum frequencies, more often where customers have smart meters, and that customers can access their bills and billing information electronically. Gas and water have their own rules, often at national level.

In the Netherlands, the Authority for Consumers and Markets (ACM) supervises energy suppliers and consumer protection in the energy market. Its rules and guidance shape what suppliers must provide and how.

For your portal, these requirements are not optional extras:

- **Show the elements the rules require**, in plain language, with explanations for terms customers do not know.
- **Provide historical consumption** for comparison, such as the same period last year.
- **Offer documents in durable form**, alongside the in-app view.
- **Keep content and templates configurable**, since regulatory requirements change.

## Get Meter Data Right

Everything in a utility portal depends on meter data: readings, consumption per period and, with smart meters, detailed interval data. Data quality problems are common:

- **Estimated readings** when actual readings are missing.
- **Corrections** after a meter replacement or a fault.
- **Gaps** in smart meter data due to communication problems.
- **Different sources**: network operators, metering companies, customer-submitted readings.

Customers lose trust quickly when numbers change without explanation. The portal should show whether a value is measured or estimated, explain corrections and let customers submit readings with a photo of the meter when needed. Behind the scenes, your system must store each version of a reading with its source, so that bills can be reproduced and disputes resolved.

Smart meter data also brings privacy questions. Detailed consumption can reveal when people are at home, asleep or away. Under the General Data Protection Regulation, it is personal data. Define purposes, ask for consent where required for more detailed analysis and keep the most granular data only as long as needed.

## Prevent Surprises With Advance Payments

Many utilities charge monthly advance payments and settle once a year based on actual consumption. When prices or consumption change, the settlement can bring a large extra bill or refund. Surprises drive complaints and payment problems.

A portal can prevent most of them:

- **Projected settlement**: compare consumption so far and expected consumption with the advance payments made, and show the expected outcome.
- **Advice on advance payments**: suggest an adjustment when the projection shows a large gap.
- **Self-service changes** within limits set by the utility, effective from the next payment.
- **Alerts** when consumption rises sharply compared with the same period last year.

These features depend on reliable meter data, current tariffs and a calculation the utility trusts. Agree on the method and its limits, and explain clearly that projections are estimates.

## Support Dynamic and Time-of-Use Tariffs

The energy transition is bringing more variable pricing: dynamic contracts that follow wholesale prices, time-of-use tariffs and feed-in compensation for solar panels. EU electricity rules also give customers with smart meters the right to dynamic price contracts from suppliers above a certain size. These products only work when customers can see when energy is cheap or expensive and what their consumption cost.

For your platform, that means:

- **Price data** per hour or shorter interval, published in advance where possible.
- **Consumption at matching intervals** from smart meters, with honest handling of gaps.
- **Cost calculation** per interval, including taxes and fixed charges, explained clearly.
- **Notifications** about cheap or expensive periods, with preferences set by the customer.
- **Integration with devices** such as home batteries, heat pumps and electric vehicle chargers, where customers allow it, to shift consumption automatically.

Dynamic tariffs also shift risk to customers, so clarity about price spikes and how to avoid them is a consumer protection matter, not just a feature.

## Serve Customers With Solar Panels

Households with solar panels both consume and feed electricity into the grid, and their bills depend on how feed-in is compensated. In the Netherlands, the net metering scheme known as the salderingsregeling ends on 1 January 2027, after which suppliers compensate feed-in separately and may charge feed-in costs. Customers will want to see how much they produced, used themselves and fed back, and what it earned or cost them per period. That requires separate import and export data from the meter, clear tariff rules for feed-in and explanations that help customers decide whether to shift consumption, add a home battery or change contract.

## Make Moving and Switching Painless

Moving house is one of the most common reasons to contact a utility. A good portal lets customers report the move date, submit meter readings for both addresses, set up supply at the new address and receive a final bill for the old one. Many problems arise from wrong dates and readings, so the flow should validate inputs and confirm what happens next.

Switching supplier is a right that EU rules protect, with technical processes to be completed within set periods. If you are building for a supplier, onboarding switchers smoothly, with clear information on start dates and first payments, is a competitive advantage. If you are building for a network operator or a software provider, the switching processes must follow market rules and data exchanges.

## Help Customers in Payment Difficulty Early

Energy and water are essential services. Customers who fall behind need help, and national rules often limit disconnection, for example during winter or for vulnerable households, and may require contact attempts and referrals to debt assistance before disconnection is allowed. EU electricity rules also require member states to protect vulnerable customers and energy poverty is a policy concern across Europe.

The portal can make a difference:

- **Early warnings** when a payment fails, with simple options to pay or arrange.
- **Payment arrangements** that customers can set up themselves within the utility's rules.
- **Signals for help**: an easy way to say "I am in difficulty" that triggers contact from a trained team and information on debt assistance, rather than automated escalation.
- **Consistent records** of contact attempts and arrangements, which regulators may require before any disconnection.

Design these flows with care. Customers in difficulty often avoid contact; a respectful, simple digital route can bring them in before debts grow.

## Integrate With Billing Systems That Were Not Built for Apps

Utilities typically run large billing and customer information systems that handle contracts, tariffs, meter data and invoicing. Many are batch-oriented, with data updated overnight and limited interfaces. A modern portal often needs an integration layer between the app and these systems:

- **APIs or middleware** that expose customer, contract, consumption and invoice data.
- **Caching and synchronisation**, so the app stays fast even when the billing system is slow.
- **Clear consistency rules**: what the customer sees in the app must match what the billing system will invoice.
- **Change requests**, such as a new advance payment or a move, sent to the billing system with confirmation and error handling.

Budget for this layer. It is often the largest part of the work and the main reason utility portals are delayed.

## Make the Portal Accessible and Inclusive

Utility customers include older people, people with disabilities, people with limited digital skills and people who do not read the national language well. Follow the Web Content Accessibility Guidelines, keep language plain, offer translations where relevant and maintain alternative channels for customers who cannot use the app. A portal that excludes vulnerable customers creates calls and complaints instead of reducing them.

## Secure Accounts and Data

Utility accounts contain addresses, bank details, consumption patterns and sometimes information about vulnerability. Use strong authentication, protect changes to bank details and contact information with extra verification and follow recognised mobile security practices such as the OWASP Mobile Application Security Verification Standard. Utilities are also part of critical infrastructure, and many fall under national and EU cybersecurity rules, which may apply to the systems your portal connects to.

## Measure What Matters

Track from launch:

- Share of contacts resolved through self-service.
- Calls about bills and settlements, before and after.
- Accuracy of settlement projections compared with actual settlements.
- Meter reading submissions and disputes.
- Payment arrangement uptake and success.
- Portal adoption among different customer groups, including older customers.

## Plan for Change

App store review is rarely the bottleneck; Apple typically reviews at least half of submissions within 24 hours and 90 percent within 48 hours. Tariffs, texts, regulatory content and arrangement rules should be managed in configuration, so that the frequent changes in energy markets do not require app releases.

## What to Build First

For an energy supplier:

1. Secure login and account overview with contracts and addresses.
2. Bills and billing information meeting regulatory requirements, with explanations.
3. Consumption history and meter reading submission with photo.
4. Projected settlement and self-service advance payment changes.
5. Moving and contract change flows.
6. Payment arrangements and a route for customers in difficulty.
7. An integration layer with the billing system.

Dynamic tariff features and device integrations can follow once the core is reliable.

## Common Mistakes

- Treating the portal as a skin on the billing system without an integration layer.
- Showing estimated readings as if they were measured.
- No settlement projection, leaving customers surprised every year.
- Automated escalation for customers in difficulty.
- Detailed smart meter data kept without clear purpose.
- Inaccessible design that pushes vulnerable customers to the phone.

## How Manifera Helps Utilities and Energy Founders

Manifera builds customer portals and apps for energy and utility companies: billing system integration layers, meter data visualisation, settlement projections, dynamic tariff features, move and switch flows, payment arrangements and accessible design. Our project leads in Amsterdam, at Herengracht 420, work with you on scope and European and Dutch requirements, while our engineering teams in Ho Chi Minh City build and test the platform. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [mobile app development services](https://www.manifera.com/services/mobile-app-development/) or [talk to our team](https://www.manifera.com/contact-us/).

## Frequently Asked Questions (FAQ)

### (Scenario: new energy supplier designing bills) What must an electricity bill show?

Directive 2019/944 requires accurate, clear and comparable bills and billing information, with minimum content set out in its Annex I, such as price, consumption, contract details, switching information and dispute contacts.

### (Scenario: customer surprised by an annual settlement) How can the portal prevent large extra bills?

By projecting the settlement from consumption so far, advising on advance payments and alerting customers when consumption rises sharply.

### (Scenario: founder launching dynamic tariffs) What data does a dynamic tariff app need?

Interval prices, matching smart meter consumption, transparent cost calculation including taxes and fixed charges, and clear warnings about price spikes.

### (Scenario: utility handling arrears) How should the portal treat customers who cannot pay?

Offer early warnings, self-service arrangements and an easy way to ask for help, and follow national rules on contact and disconnection protections.

### (Scenario: CTO planning the project) Why do utility portals take longer than expected?

Because billing systems are often batch-based with limited interfaces, so an integration layer is needed to keep the app fast and consistent with invoicing.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: new energy supplier designing bills) What must an electricity bill show?", "acceptedAnswer": {"@type": "Answer", "text": "Directive 2019/944 requires clear, accurate, comparable bills with minimum content set out in Annex I."}},
    {"@type": "Question", "name": "(Scenario: customer surprised by an annual settlement) How can the portal prevent large extra bills?", "acceptedAnswer": {"@type": "Answer", "text": "Settlement projections, advance payment advice and consumption alerts."}},
    {"@type": "Question", "name": "(Scenario: founder launching dynamic tariffs) What data does a dynamic tariff app need?", "acceptedAnswer": {"@type": "Answer", "text": "Interval prices, matching consumption, transparent cost calculation and price spike warnings."}},
    {"@type": "Question", "name": "(Scenario: utility handling arrears) How should the portal treat customers who cannot pay?", "acceptedAnswer": {"@type": "Answer", "text": "Early warnings, self-service arrangements, easy help requests and compliance with disconnection protections."}},
    {"@type": "Question", "name": "(Scenario: CTO planning the project) Why do utility portals take longer than expected?", "acceptedAnswer": {"@type": "Answer", "text": "Batch-based billing systems need an integration layer for speed and consistency."}}
  ]
}
</script>
