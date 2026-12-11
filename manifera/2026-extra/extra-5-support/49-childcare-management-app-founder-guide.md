---
title: "What a Non-Technical Founder Should Know About Mobile App Development Before Building a Childcare Management App"
keywords: "childcare management app development, kinderopvang software, daycare parent app, child-staff ratio BKR, mobile app development"
buyer_stage: "Awareness"
target_persona: "Non-Technical Founder"
---

# What a Non-Technical Founder Should Know About Mobile App Development Before Building a Childcare Management App

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "What a Non-Technical Founder Should Know About Mobile App Development Before Building a Childcare Management App",
  "description": "A founder's guide to building a childcare management app, with a focus on the Netherlands: who the users are, registration and staff screening, child-to-staff ratios, attendance and pickup safety, parent communication and photos, contracts and billing, childcare allowance documents, children's data and what to build first.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "inLanguage": "en",
  "about": [{"@type": "Thing", "name": "Childcare management app"}, {"@type": "Thing", "name": "Mobile app development"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Landelijk Register Kinderopvang", "url": "https://www.landelijkregisterkinderopvang.nl/"},
    {"@type": "CreativeWork", "name": "1Ratio BKR calculator", "url": "https://www.1ratio.nl/"},
    {"@type": "CreativeWork", "name": "General Data Protection Regulation (EU) 2016/679", "url": "https://eur-lex.europa.eu/eli/reg/2016/679/oj"},
    {"@type": "CreativeWork", "name": "OWASP Mobile Application Security Verification Standard", "url": "https://mas.owasp.org/MASVS/"},
    {"@type": "CreativeWork", "name": "European Accessibility Act, Directive (EU) 2019/882", "url": "https://eur-lex.europa.eu/eli/dir/2019/882/oj"},
    {"@type": "CreativeWork", "name": "Apple App Review", "url": "https://developer.apple.com/distribute/app-review/"}
  ]
}
</script>

Childcare is one of the most regulated and emotionally sensitive services a business can run. Parents hand over the most important people in their lives every morning. Organisations must meet strict rules on staff qualifications, child-to-staff ratios, safety and health, while running a business with tight margins, waiting lists, flexible contracts and complex billing. Staff work with children all day and have little time for screens.

Software for childcare must therefore serve three very different groups at once: managers and planners who need compliance and finances under control, pedagogical staff who need fast, simple tools on the group floor, and parents who want reassurance, information and easy administration. For a non-technical founder, the key decisions are about how these groups use the product, how regulatory rules are built in and how sensitive information about children is protected. This guide focuses on the Dutch market, where many of these rules are particularly detailed, but most principles apply elsewhere in Europe.

## Key Takeaways

- **Design for three user groups**: management, group staff and parents, each with different needs and devices.
- **Regulation is part of the product.** In the Netherlands, registration, staff screening and child-to-staff ratios are legal requirements.
- **Ratios must be planned and monitored** across the day as children arrive and leave.
- **Attendance and pickup authorisation** are safety features, not administration.
- **Children's data and photos need strict protection** and clear parental choices.
- **Billing is complex**: contracts, flexible hours, swaps, and documents parents need for childcare allowance.

## Know Your Users and Their Context

A childcare management platform usually includes:

- **A management and planning environment**: placements, waiting lists, contracts, staff rosters, ratio planning, billing and reporting. Used on desktops by office staff.
- **A group app** for pedagogical staff, used on tablets in the group: attendance, daily activities, observations, messages to parents, incidents.
- **A parent app**: daily updates, photos, messages, requests for extra days or swaps, invoices and documents.

The group app must work in seconds. A pedagogical professional with a crying toddler on one arm cannot navigate deep menus. Large buttons, quick actions and an overview of the group at a glance matter more than features. Ask your development partner to test designs with real staff, on the group floor, early.

## Build Regulatory Requirements Into the Core

In the Netherlands, childcare is regulated under the Childcare Act (Wet kinderopvang) and related regulations. Several requirements affect software directly:

- **Registration of locations.** Childcare locations must be registered in the Landelijk Register Kinderopvang, the national register, which parents also use to check providers. Your system should store each location's registration details.
- **Staff screening.** People working in childcare must be registered in the Personenregister kinderopvang, linked to a certificate of good conduct and continuous screening. Your planning should prevent rostering staff whose registration or link to the organisation is missing.
- **Qualifications.** Pedagogical staff need recognised qualifications, and rules exist for trainees and support staff counting towards ratios. Store qualifications with dates and use them in planning.
- **Inspections.** Municipal health services inspect providers. Good records of ratios, rosters, incidents and policies make inspections easier.

Rules change over time, and they differ by type of care, such as day care, out-of-school care and childminders. Keep rule parameters in configuration, not hardcoded, so that updates do not require redevelopment.

## Plan and Monitor Child-to-Staff Ratios

The child-to-staff ratio, in Dutch the beroepskracht-kindratio or BKR, determines how many qualified professionals must be present for a group, depending on the number and ages of children. The Dutch government provides an official online calculator, 1Ratio, to determine the required number of professionals for a group composition. Rules also allow limited deviations from the ratio for a set number of hours per day under conditions.

For software, this means:

- **Planning ahead**: when placements and rosters are made, the system should calculate the required staffing per group per part of day and flag shortages.
- **Monitoring the day**: as children are checked in and out and staff come and go, the system should show whether the group meets the ratio.
- **Documenting deviations**: when the ratio is temporarily not met within the allowed rules, record when and why.
- **Using the official logic**: make sure your calculation matches the official rules, and test it against the government calculator for many group compositions.

Ratio compliance is a legal requirement and a major cost driver, since staff are the largest expense. Good planning tools that optimise rosters within the rules are one of the strongest selling points for childcare software.

## Make Attendance and Pickup Safe

Knowing exactly which children are present is a safety issue, especially during evacuations. The group app should make check-in and check-out fast and reliable, with a clear overview of who is present and who is expected.

Pickup deserves special attention:

- **Authorised persons** per child, registered by parents, with photos where possible.
- **Temporary authorisations** for a grandparent or friend on a specific day, set by a parent in the app and visible to staff.
- **Alerts** when someone not authorised is recorded as picking up.
- **Custody restrictions** where courts limit a parent's access, which must be visible to staff without exposing sensitive details to others.

Offline support matters here: if the network fails, staff must still see who is present and who may collect each child.

## Record Incidents and Medication Properly

Accidents, injuries, allergic reactions and medication are part of childcare. Each needs a reliable record. When staff give medication, the organisation typically needs the parent's written instruction and consent, the dose, the time it was given and who gave it. Incidents should be recorded with time, description, actions taken and parent notification, and serious incidents may need to be reported further. A structured incident and medication module in the group app, with quick entry and automatic notification to parents and managers, protects children and the organisation alike. Analysis of incident records also shows where safety policies or room layouts need attention.

## Support Out-of-School Care Logistics

Out-of-school care adds its own complexity. Children must be collected from several schools at different times, sometimes by staff on foot, by bike or by bus. Schools have different holiday dates and study days. Children attend clubs and sports and need to be dropped off and collected again. The platform should give staff a daily overview of which children come from which school and when, which children have activities elsewhere and which parents have reported absence. Missing a child at a school gate is one of the most serious incidents in out-of-school care, so these lists must be accurate, available offline and confirmed at each step.

## Communicate With Parents Without Overloading Staff

Parents value updates about their child's day: meals, sleep, nappy changes for babies, activities and observations. Photos are especially appreciated. But every update takes staff time away from children.

Good practices:

- **Quick logging** with templates and taps rather than typing.
- **Group updates** for shared activities, with individual notes only where needed.
- **Messaging** with response expectations and quiet hours, so staff are not expected to reply during busy moments.
- **Observation and development tracking** aligned with the organisation's pedagogical approach, with periodic reports shared with parents.

## Protect Children's Data and Photos

Data about children is personal data under the General Data Protection Regulation, and children merit specific protection. Childcare records can include health information such as allergies, medication, medical conditions and development concerns, which are special category data.

Design principles:

- **Least privilege**: staff see children in their groups; health and family details are restricted to those who need them.
- **Photos**: parents must be able to choose whether their child may be photographed and for what purposes, such as the parent app only, internal use or publication. The app must enforce these choices, for example by preventing a child without consent from being tagged or shown in group photos sent to other parents.
- **Group photos**: sharing a photo of several children with all parents of the group exposes each child to other parents. Make sure consent covers this or limit sharing.
- **Retention**: define how long records are kept after a child leaves, and delete or archive accordingly.
- **Security**: strong authentication for parents and staff, secure storage on shared tablets and protection of data in transit and at rest, following a recognised standard such as the OWASP Mobile Application Security Verification Standard for the apps.

Shared tablets on the group floor need particular attention: staff should log in quickly, sessions should lock automatically and no data should remain accessible on a lost device.

## Handle Contracts and Billing Correctly

Childcare billing is more complex than a monthly subscription:

- **Contracts** per child for specific days and hours, with different rates for day care and out-of-school care.
- **Flexible care**: some contracts are based on hours used, booked in advance.
- **Extra days and swaps**: parents request additional days or exchange days, subject to availability and the ratio.
- **School holidays** for out-of-school care.
- **Rate changes** each year.
- **Payment** by direct debit, with handling of failed collections.

In the Netherlands, most working parents receive childcare allowance (kinderopvangtoeslag) through the tax authority's benefits service. The amount depends on hours of care, the hourly rate and the parents' income. Parents need accurate information about contracted hours and rates and an annual statement from the provider. Errors here cause real financial problems for families, so billing data must be accurate, consistent and easy for parents to check in the app.

## Manage Waiting Lists and Placements

Demand for childcare often exceeds supply. Waiting lists, placement offers, preferred start dates and sibling priority are part of daily work. The planning environment should show future capacity per group, considering ratios, ages and contract days, so that placement decisions are made with full information. Parents appreciate seeing the status of their request in the app.

## Measure What Matters

Track from launch:

- Ratio compliance and documented deviations per location.
- Staffing cost per child-hour against planned levels.
- Occupancy per group and part of day.
- Time staff spend on app logging per day.
- Parent engagement with updates and documents.
- Billing errors and corrections.

## Plan for Change

App store review is rarely a bottleneck: Apple typically reviews at least half of submissions within 24 hours and 90 percent within 48 hours. The real issue is rules and rates hardcoded in software. Keep ratio parameters, rates, contract types and document templates configurable.

## What to Build First

A realistic first release for a childcare organisation:

1. Child, family and contract records with authorised pickup persons.
2. Staff records with qualifications and Personenregister status.
3. Roster planning with ratio calculation per group and part of day.
4. A group app for attendance, pickup checks and quick daily logs, with offline support.
5. A parent app with updates, photos respecting consent, messages and requests for extra days.
6. Billing with contracts, extra days, direct debit and annual statements.
7. Role-based access and audit logs.

## Common Mistakes

- Designing the group app like an office application.
- Hardcoding ratio rules.
- Rostering without checking staff registration and qualifications.
- Group photos shared without respecting each child's consent.
- Pickup authorisations kept on paper.
- Billing data that does not match what parents need for allowances.

## How Manifera Helps Childcare Founders

Manifera builds platforms for education and childcare organisations: planning and ratio engines, group apps for tablets with offline support, parent apps, consent-aware photo sharing, billing integrations and secure handling of children's data. Our project leads in Amsterdam, at Herengracht 420, understand the Dutch regulatory context and work with you on scope, while our engineering teams in Ho Chi Minh City build and test the product. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [mobile app development services](https://www.manifera.com/services/mobile-app-development/) or [talk to our team](https://www.manifera.com/contact-us/).

## Frequently Asked Questions (FAQ)

### (Scenario: founder entering the Dutch market) Which childcare rules affect the software most?

Location registration in the Landelijk Register Kinderopvang, staff registration in the Personenregister kinderopvang, qualification rules and child-to-staff ratios. Build them into planning and records, with parameters in configuration.

### (Scenario: planner rostering staff) How should the software calculate ratios?

It should calculate the required professionals per group from the number and ages of children, following the official rules, tested against the government's 1Ratio calculator, and monitor them during the day.

### (Scenario: parent worried about photos) Can parents decide whether their child appears in photos?

They should. The app must record consent per purpose and enforce it, including in group photos shared with other parents.

### (Scenario: staff at pickup time) How does the app prevent a child leaving with the wrong person?

By recording authorised persons, allowing parents to add temporary authorisations, showing photos and restrictions to staff and alerting when an unauthorised person is recorded.

### (Scenario: parent applying for childcare allowance) What does the app need to provide?

Accurate contracted hours, rates and invoices, plus an annual statement, so parents can apply for and check their childcare allowance correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: founder entering the Dutch market) Which childcare rules affect the software most?", "acceptedAnswer": {"@type": "Answer", "text": "Location registration, staff registration in the Personenregister, qualifications and child-to-staff ratios."}},
    {"@type": "Question", "name": "(Scenario: planner rostering staff) How should the software calculate ratios?", "acceptedAnswer": {"@type": "Answer", "text": "From the number and ages of children following official rules, tested against the 1Ratio calculator, with live monitoring."}},
    {"@type": "Question", "name": "(Scenario: parent worried about photos) Can parents decide whether their child appears in photos?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; record consent per purpose and enforce it, including in group photos."}},
    {"@type": "Question", "name": "(Scenario: staff at pickup time) How does the app prevent a child leaving with the wrong person?", "acceptedAnswer": {"@type": "Answer", "text": "Authorised persons, temporary authorisations, photos, visible restrictions and alerts."}},
    {"@type": "Question", "name": "(Scenario: parent applying for childcare allowance) What does the app need to provide?", "acceptedAnswer": {"@type": "Answer", "text": "Accurate contracted hours, rates, invoices and an annual statement."}}
  ]
}
</script>
