---
title: "What a Non-Technical Founder Should Know About Mobile App Development Before Building an Employee Benefits App"
keywords: "employee benefits app development, benefits platform, flexible benefits budget, werkkostenregeling software, mobile app development"
buyer_stage: "Awareness"
target_persona: "Non-Technical Founder"
---

# What a Non-Technical Founder Should Know About Mobile App Development Before Building an Employee Benefits App

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "What a Non-Technical Founder Should Know About Mobile App Development Before Building an Employee Benefits App",
  "description": "A founder's guide to building an employee benefits app: who buys and who uses it, eligibility rules from contracts and collective agreements, flexible budgets, tax treatment such as the Dutch work-related costs scheme, payroll and HR integration, employee data and consent, supplier integrations, adoption and what to build first.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "inLanguage": "en",
  "about": [{"@type": "Thing", "name": "Employee benefits app"}, {"@type": "Thing", "name": "Mobile app development"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Belastingdienst: werkkostenregeling", "url": "https://www.belastingdienst.nl/wps/wcm/connect/nl/personeel-en-loon/content/werkkostenregeling"},
    {"@type": "CreativeWork", "name": "General Data Protection Regulation (EU) 2016/679", "url": "https://eur-lex.europa.eu/eli/reg/2016/679/oj"},
    {"@type": "CreativeWork", "name": "EDPB Guidelines 05/2020 on consent", "url": "https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-052020-consent-under-regulation-2016679_en"},
    {"@type": "CreativeWork", "name": "Web Content Accessibility Guidelines 2.2", "url": "https://www.w3.org/TR/WCAG22/"},
    {"@type": "CreativeWork", "name": "OWASP Mobile Application Security Verification Standard", "url": "https://mas.owasp.org/MASVS/"},
    {"@type": "CreativeWork", "name": "Apple App Review", "url": "https://developer.apple.com/distribute/app-review/"}
  ]
}
</script>

Employee benefits are a large part of what employers spend on their people, and a part employees often barely understand. Many do not know what they are entitled to, which budgets they can use, how a bicycle plan or training budget works or what happens to unused hours at the end of the year. HR teams answer the same questions repeatedly and process forms by hand, while finance worries about the tax consequences of every choice.

A benefits app can change that by showing each employee what they have, letting them make choices themselves and handling the administration and tax rules behind the scenes. For a non-technical founder, the challenge is that benefits are full of rules: from employment contracts, collective labour agreements, company policies and tax law. Those rules differ per employer and per employee, and they change every year. This guide explains the decisions that matter before development starts, with examples from the Netherlands, where flexible budgets and the work-related costs scheme are common.

## Key Takeaways

- **Your buyer is the employer; your user is the employee.** Both must see value.
- **Eligibility rules are the core of the product.** They come from contracts, collective agreements and policies, and they must be configurable.
- **Tax treatment determines what is possible.** In the Netherlands, the work-related costs scheme shapes many benefits.
- **Payroll integration is essential**, since most choices change salary or deductions.
- **Employee data needs care**, and consent is rarely the right legal basis in employment.
- **Adoption depends on clarity**: employees use benefits they understand.

## Understand Who Buys and Who Uses

Benefits platforms have two audiences:

- **The employer**, usually HR and finance, buys the platform to reduce administration, control costs, stay compliant and make benefits more attractive in recruitment and retention.
- **Employees** use it to see their benefits, make choices and request reimbursements.

Some platforms also serve **benefit suppliers**, such as bicycle lease companies, training providers or insurers, who offer products through the platform, and **payroll providers** who process the results. Decide early whether you are building software for employers, a marketplace of benefits or both, since it changes your revenue model, integrations and data flows.

## Model Eligibility Rules Carefully

Who gets what is determined by layers of rules:

- **Employment contract**: hours, salary, start date, type of contract.
- **Collective labour agreement**: many Dutch sectors have collective agreements that define budgets such as an individual choice budget, often expressed as a percentage of salary, and the options employees can spend it on.
- **Company policy**: lease car rules, home working allowance, training budgets, bicycle plans, phone and laptop policies.
- **Tax rules**: what can be provided tax-free, under which conditions and up to which amounts.

The system must calculate entitlements per employee, pro rata for part-time and partial years, and update them when contracts change. Rules change annually with new agreements, tax amounts and policies. Ask your development partner to build a rules engine where HR or your implementation team can configure rules per employer without code, with effective dates and version history. Hardcoding rules is the most common reason benefits platforms become impossible to maintain.

## Handle Tax Treatment Correctly

In the Netherlands, the work-related costs scheme (werkkostenregeling) determines how many allowances and benefits provided by employers are taxed. Employers have a free allowance, a percentage of the total taxable wage bill, within which they can provide allowances and benefits tax-free; amounts above it are taxed at a final levy paid by the employer. Some items are specifically exempt, valued at zero or subject to specific rules, such as certain work-related tools, travel allowances and home working allowances within set amounts. The tax authority publishes the rules and amounts, which change over time.

For your platform, this means:

- **Classify each benefit** according to its tax treatment, configurable as rules change.
- **Track use of the free allowance** at employer level, so finance can see how much remains and what a new benefit would cost.
- **Support exchanges** between gross salary and tax-favoured benefits where collective agreements and tax rules allow, with clear rules and limits.
- **Produce data for payroll** so that taxes are calculated correctly.

Other countries have different systems. If you plan to expand, separate tax logic per country from the rest of the platform.

## Integrate With Payroll and HR Systems

Most benefit choices affect salary: a deduction for a bicycle plan, a payout from a choice budget, a reimbursement added to the next salary. The benefits platform must exchange data with payroll reliably:

- **Employee master data** from the HR system: contracts, hours, salary, start and end dates.
- **Choices and reimbursements** sent to payroll with the right codes and periods.
- **Confirmations** back from payroll, so employees see what was processed.
- **Corrections** when choices are cancelled or contracts change retroactively.

Payroll deadlines are strict. A choice made after the cut-off must move to the next period automatically, and employees must see this. Integration with the most common payroll and HR systems in your target market is a major part of the work; budget for it and test it thoroughly with real payroll cycles.

## Get Joiners, Leavers and Mid-Year Changes Right

Most benefits errors happen at the edges of employment. A new employee who starts in October should receive a pro rata budget, not a full year. An employee who moves from full-time to part-time in May needs entitlements recalculated from that date. Someone on long-term leave may keep some benefits and not others, depending on the collective agreement and company policy. When employees leave, unused budgets may be paid out, forfeited or settled in the final salary, a leased bicycle may need to be bought out or returned and reimbursements still in progress must be finished or cancelled. Each of these cases has rules, and each touches payroll. Design the platform to react to contract events from the HR system automatically: recalculate entitlements with effective dates, notify the employee of what changes, create the payroll items for the final settlement and close the account after the required retention period. Test these scenarios with real examples from your first customers before launch, since a single wrong final settlement damages trust in the whole platform.

## Make Reimbursements Easy and Verifiable

Many benefits involve reimbursements: training courses, sports subscriptions, home office equipment, travel. Employees want to submit a receipt from their phone and get paid quickly. Employers need proof that the expense fits the policy.

Design the flow to:

- **Capture receipts** with the phone camera and extract key details.
- **Check against policy** automatically: category, amount, budget remaining, eligibility.
- **Route exceptions** to the right approver, with clear reasons.
- **Store evidence** for tax audits for the required period.
- **Detect duplicates** such as the same receipt submitted twice.

## Protect Employee Data and Avoid Relying on Consent

A benefits platform holds salary, contract details, bank accounts, family situations for some benefits and sometimes health-related information, such as when benefits include insurance or wellbeing programmes. Under the General Data Protection Regulation, this needs a clear legal basis, purpose limitation and strong security.

Employment is a special context. The European Data Protection Board's guidelines on consent explain that, because of the imbalance of power between employer and employee, consent will rarely be a valid legal basis for processing employee data by the employer. Most processing in a benefits platform should rely on other bases, such as the employment contract or legal obligations. Where an employee chooses a voluntary benefit, design it so that participation is truly optional and the employer sees only what it needs.

Some information must not reach the employer at all. Health information in wellbeing or insurance benefits, for example, should be processed by the relevant provider, with the employer seeing at most aggregated or anonymised results. Build access controls so that HR, managers, finance and suppliers see different data. Secure the app and its local storage following a recognised standard such as the OWASP Mobile Application Security Verification Standard.

## Integrate Benefit Suppliers

If employees can choose benefits from external suppliers, such as bicycle leasing, training platforms, gym networks or electronics, integrations matter:

- **Eligibility and budget checks** before an order is placed with the supplier.
- **Order status** back from the supplier.
- **Financial settlement** between employer, supplier and payroll.
- **End-of-employment rules**, for example what happens to a leased bicycle when an employee leaves.

Start with a few high-demand benefits and integrate them properly rather than listing many suppliers with manual processes behind them. Agree with each supplier who handles customer service for employees, how quickly order changes are reported and what data the supplier receives, since every supplier connection is also a data sharing arrangement that must be documented.

## Drive Adoption With Clarity

Employers often see low use of benefits they pay for, simply because employees do not know about them or find the process too complicated. The app can fix that:

- **A personal overview** of all benefits and budgets, with remaining amounts and deadlines.
- **Plain language** explanations of each benefit, including the net effect on salary where relevant.
- **Reminders** before budgets expire or choice windows close.
- **Simple choices** with a few steps, available on mobile.
- **Accessibility** for all employees, following the Web Content Accessibility Guidelines, and support for the languages your workforce speaks.

Show employees the total value of their package, including employer pension contributions and insurance where data is available. Many underestimate what their employer spends on them, and making it visible supports retention.

## Give Employers Insight and Control

HR and finance need:

- **Configuration** of benefits, budgets and rules per group of employees.
- **Approval workflows** where needed.
- **Dashboards** on use, costs, remaining free allowance and trends.
- **Exports** for finance and audits.
- **Communication tools** to announce new benefits or deadlines.

## Measure What Matters

Track from launch:

- Share of employees who log in and make at least one choice per year.
- Use of budgets and benefits by group.
- HR questions and manual forms, before and after.
- Payroll corrections caused by benefits data.
- Reimbursement processing time.
- Employer retention and expansion of modules.

## Plan for Change

App store review is rarely the bottleneck; Apple typically reviews at least half of submissions within 24 hours and 90 percent within 48 hours. The real challenge is the annual change cycle of collective agreements, tax amounts and company policies. A configurable rules engine with effective dates is what keeps the platform maintainable.

## What to Build First

For employers in one country:

1. Employee profiles synced from the HR system.
2. A rules engine for eligibility and budgets per employer, with effective dates.
3. A personal overview of benefits and budgets.
4. Two or three high-demand benefits, such as a choice budget, a bicycle plan and a training budget.
5. Reimbursements with receipt capture and policy checks.
6. Payroll export with cut-off handling and confirmations.
7. Employer configuration, approvals and dashboards, including free allowance tracking.

## Common Mistakes

- Hardcoding benefit rules per customer.
- Ignoring tax treatment until finance raises it.
- Manual payroll handovers.
- Relying on employee consent for core processing.
- Letting employers see health-related data from wellbeing benefits.
- Launching with a long list of suppliers and no integrations.

## How Manifera Helps HR Tech Founders

Manifera builds HR and benefits platforms: configurable rules engines, employee apps, HR and payroll integrations, reimbursement flows with receipt capture, supplier integrations and employer dashboards, with careful handling of employee data. Our project leads in Amsterdam, at Herengracht 420, understand Dutch employment and tax contexts and work with you on scope, while our engineering teams in Ho Chi Minh City build and test the platform. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [mobile app development services](https://www.manifera.com/services/mobile-app-development/) or [talk to our team](https://www.manifera.com/contact-us/).

## Frequently Asked Questions (FAQ)

### (Scenario: founder scoping a benefits platform) Why is a rules engine so important?

Eligibility and budgets depend on contracts, collective agreements, company policies and tax rules that differ per employer and change every year. A configurable engine with effective dates avoids rebuilding the product each year.

### (Scenario: finance manager in the Netherlands) How does the work-related costs scheme affect benefits?

It gives employers a tax-free allowance based on the wage bill, with a final levy above it and specific exemptions. The platform should classify benefits and track use of the free allowance.

### (Scenario: HR team worried about privacy) Can we rely on employee consent to process their data?

Rarely. The EDPB notes that consent is seldom valid in employment because of the power imbalance. Use other legal bases and keep voluntary benefits truly optional.

### (Scenario: payroll team) How should benefit choices reach payroll?

Through an integration that sends choices with the right codes and periods, respects cut-off dates, returns confirmations and handles corrections.

### (Scenario: employer with low benefit uptake) How can the app increase use of benefits?

Show each employee a personal overview with budgets and deadlines, explain benefits in plain language, send reminders and keep choices simple on mobile.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: founder scoping a benefits platform) Why is a rules engine so important?", "acceptedAnswer": {"@type": "Answer", "text": "Benefit rules differ per employer and change yearly; a configurable engine with effective dates keeps the product maintainable."}},
    {"@type": "Question", "name": "(Scenario: finance manager in the Netherlands) How does the work-related costs scheme affect benefits?", "acceptedAnswer": {"@type": "Answer", "text": "It provides a tax-free allowance with a final levy above it and specific exemptions; track and classify benefits accordingly."}},
    {"@type": "Question", "name": "(Scenario: HR team worried about privacy) Can we rely on employee consent to process their data?", "acceptedAnswer": {"@type": "Answer", "text": "Rarely; use other legal bases and keep voluntary benefits optional."}},
    {"@type": "Question", "name": "(Scenario: payroll team) How should benefit choices reach payroll?", "acceptedAnswer": {"@type": "Answer", "text": "Via integration with codes, periods, cut-off handling, confirmations and corrections."}},
    {"@type": "Question", "name": "(Scenario: employer with low benefit uptake) How can the app increase use of benefits?", "acceptedAnswer": {"@type": "Answer", "text": "Personal overviews, plain language, reminders and simple mobile choices."}}
  ]
}
</script>
