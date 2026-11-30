---
title: "Penetration Testing Before Go-Live: Scoping, Timing and Fixing Findings"
keywords: "penetration testing before go-live, application penetration test scoping, pentest custom software, owasp wstg testing, retest pentest findings"
buyer_stage: "Decision"
target_persona: "CTO / Project Sponsor"
---

# Penetration Testing Before Go-Live: Scoping, Timing and Fixing Findings

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Penetration Testing Before Go-Live: Scoping, Timing and Fixing Findings",
  "description": "A practical guide to penetration testing custom software before go-live: what a pentest is and is not, when to schedule it in the project, defining scope and rules of engagement, black, grey and white box approaches, test environments and data, using OWASP testing guidance, reading the report, prioritising and fixing findings, retesting, budgeting and building security testing into the development process so the pentest finds less.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-11",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/penetration-testing-before-go-live"},
  "citation": [
    {"@type": "CreativeWork", "name": "OWASP Web Security Testing Guide", "url": "https://owasp.org/projects/web-security-testing-guide"},
    {"@type": "CreativeWork", "name": "OWASP Application Security Verification Standard", "url": "https://asvs.owasp.org/"},
    {"@type": "CreativeWork", "name": "FIRST: Common Vulnerability Scoring System", "url": "https://www.first.org/cvss/"},
    {"@type": "CreativeWork", "name": "OWASP Mobile Application Security", "url": "https://mas.owasp.org/"}
  ]
}
</script>

The new customer portal is feature-complete, user acceptance testing is nearly done and the launch date is in three weeks. Then someone asks: "Has it been pentested?" If the answer is "not yet", the project faces an uncomfortable choice between delaying launch and going live with unknown risk. Penetration testing before go-live works best when it is planned from the start, with time reserved for fixing what the testers find, not squeezed in at the end as a formality.

This guide explains how to scope, schedule and use a penetration test for custom software, and how to make sure the test finds as little as possible because security was built in earlier.

## Key Takeaways

- **A penetration test is a time-boxed attempt by skilled testers to find exploitable weaknesses**, not a guarantee of security.
- **Schedule it after features stabilise but early enough to fix findings**, typically several weeks before launch.
- **Scope precisely**: applications, APIs, mobile apps, environments, roles and what is out of bounds.
- **Grey box testing**, with accounts and documentation, gives the best value for most business applications.
- **Plan time and budget for remediation and a retest.**
- **Continuous security testing during development** reduces surprises in the pentest.

## What a Pentest Is, and Is Not

A penetration test simulates an attacker within agreed rules to identify vulnerabilities that can be exploited, and demonstrates their impact. It differs from:

- **Automated vulnerability scanning**, which finds known issues quickly but misses business logic and chained attacks.
- **Code review**, which examines source code for weaknesses but may not show exploitability.
- **Red teaming**, which tests an organisation's detection and response across people, processes and technology over a longer period.

A pentest gives a snapshot of the application at a point in time. It does not replace secure development practices, and passing a pentest does not mean the application has no vulnerabilities.

## When to Schedule It

The right moment balances stability and time:

- **Too early**: the application changes so much that findings are outdated.
- **Too late**: there is no time to fix findings before launch.

A good rule is to test a release candidate in a production-like environment, with major features complete, several weeks before go-live, and to reserve one to two weeks for fixes plus a retest. For large programmes, test in increments: the first major module, then later modules as they are completed.

## Defining Scope

A precise scope prevents misunderstandings and wasted testing time:

| Scope item | Questions to answer |
| --- | --- |
| Applications | Which web applications, admin portals and APIs? |
| Mobile apps | Which platforms and versions? |
| Environments | Test or acceptance environment that mirrors production? |
| User roles | Which roles should testers have accounts for? |
| Integrations | Which third-party services are in or out of scope? |
| Infrastructure | Hosting configuration, cloud accounts, network exposure? |
| Out of bounds | Production systems, denial-of-service testing, social engineering? |
| Timing | Test window, working hours, contact persons |

Provide testers with accounts for each relevant role, so they can test authorisation between roles, one of the most important and most commonly vulnerable areas.

## Black, Grey or White Box

- **Black box**: testers receive minimal information, simulating an external attacker. Realistic, but much time is spent on discovery.
- **Grey box**: testers receive accounts, documentation and sometimes architecture information. Most efficient for business applications.
- **White box**: testers also have source code access, combining testing with code review. Thorough, but more expensive.

For most custom business applications, grey box testing gives the best return.

## Methodology

Ask testers which methodology they follow. The OWASP Web Security Testing Guide describes a comprehensive set of tests for web applications, covering configuration, identity management, authentication, authorisation, session management, input validation, error handling, cryptography, business logic and client-side issues. The OWASP Application Security Verification Standard can be used to define the verification level expected. For mobile apps, OWASP's Mobile Application Security project provides testing guidance and a verification standard.

## Preparing the Environment and Data

- Use an environment that mirrors production configuration as closely as possible.
- Populate it with realistic test data, not real personal data.
- Inform hosting providers and third parties if required by their terms.
- Disable or adjust security controls only when agreed, for example to test the application rather than the web application firewall.
- Ensure logs are available, so you can see what testers did and whether monitoring detected it.

## Rules of Engagement

Agree in writing on test windows, contact persons, escalation for critical findings during testing, prohibited actions, handling of any data accessed and how testers identify their traffic. For critical findings, such as a vulnerability allowing access to all customer data, testers should notify you immediately rather than waiting for the report.

## Reading the Report

A good report contains:

- An executive summary with overall risk and key findings.
- A list of findings with description, evidence, affected components, severity, likelihood and impact, and remediation advice.
- Severity ratings using a recognised method, often CVSS, maintained by FIRST, sometimes adjusted for business context.
- Methodology and scope description.
- Positive observations, where controls worked well.

Be cautious of reports that consist mainly of automated scanner output, or that rate everything as critical without context.

## Prioritising and Fixing Findings

1. **Critical and high findings** block go-live unless risk is formally accepted by the business owner.
2. **Medium findings** are fixed before launch where feasible, or scheduled with a deadline.
3. **Low and informational findings** go into the backlog.

For each finding, fix the root cause, not just the instance. If testers found an authorisation flaw in one endpoint, check all endpoints with similar logic. Add automated tests that would catch the same issue in future.

## Retesting

After fixes, ask testers to retest the findings and confirm they are resolved. A retest report is valuable evidence for customers, auditors and management, and it closes the loop on the investment you made in the original test. Include the retest in the original contract to avoid delays.

## Budget and Effort

Pentest effort depends on application size, number of roles, APIs, mobile apps, integrations and depth required. A focused grey box test of a medium-sized web application often takes several days of testing plus reporting. Larger platforms with multiple applications take longer. Budget for remediation time in the development team as well as the test itself.

## Building Security In Earlier

The best pentests find little. That happens when security is part of development:

- Security requirements defined with features.
- Threat modelling for significant designs.
- Secure coding standards and peer review.
- Static analysis, dependency and secret scanning in CI.
- Automated tests for authorisation rules.
- Dynamic scanning of test environments.
- Developer training based on real findings.

Then the pentest becomes a confirmation and a source of deeper findings rather than a list of basic mistakes.

## Recurring Testing After Launch

Applications change. Schedule pentests after major releases or architectural changes, and at least annually for critical systems. Customers and regulations, such as NIS2 and DORA for financial entities, increasingly expect regular security testing as part of risk management. Combine periodic pentests with continuous automated testing.

## Choosing a Testing Provider

Penetration testing quality varies widely. When selecting a provider, ask about the experience and certifications of the individual testers who will work on your application, not only the company; request a sample report with redacted findings; ask how they test business logic and authorisation, which automated scanners rarely find; check whether retesting is included; and confirm how they handle confidential data and findings. Independence matters too: a provider that also builds your software has a conflict of interest when testing it. Many organisations work with a separate testing firm and ask the development partner to prepare the environment and fix findings.

## Business Logic: Where Real Attacks Happen

Some of the most damaging vulnerabilities are not technical flaws but logic errors: applying a discount twice, approving your own expense claim, changing a price in a request, skipping a payment step, accessing another tenant's data by changing an identifier or exceeding limits by sending requests in parallel. Scanners cannot find these, because they require understanding what the application is supposed to do. Brief testers on critical business rules and workflows, and ask them to spend explicit time on abuse scenarios. In our experience, a short session in which product owners explain the riskiest workflows to testers is one of the best investments in a pentest.

## Cloud and Infrastructure Configuration

Applications hosted in the cloud can be undermined by configuration mistakes: publicly accessible storage, overly permissive identity policies, exposed management interfaces, unencrypted databases or missing network restrictions. Decide whether the cloud configuration is in scope of the pentest or covered by a separate configuration review. Automated cloud security posture tools help continuously, but an expert review before launch catches issues that tools miss or rate incorrectly.

## Integrating Findings Into the Development Process

Every pentest finding is a lesson about the development process. After remediation, hold a short review: why did the vulnerability exist, why was it not caught earlier and what will prevent similar issues? Typical outcomes include a new automated test for authorisation rules, an extra static analysis rule, an update to coding guidelines or a training session on a specific vulnerability class. Over successive tests, the number and severity of findings should decrease, which is a useful metric for management.

## Common Mistakes

- Scheduling the pentest a few days before launch.
- Testing in an environment that differs from production.
- Providing no accounts, so authorisation is never tested.
- Treating the report as a checkbox and not fixing findings.
- Fixing symptoms instead of root causes.
- No retest, so fixes are never verified.

## Testing APIs and Integrations

Modern applications expose APIs for web frontends, mobile apps and partners, and these APIs are often where the most serious vulnerabilities hide. Provide testers with API documentation, such as OpenAPI specifications, and tokens for different roles. Ask them to test authorisation for every object and function, rate limiting, input validation, mass assignment, error handling and exposure of internal data. Integrations with third parties, such as payment providers, identity providers and webhooks, deserve attention too: verify signature validation, replay protection and handling of unexpected payloads. The OWASP API Security Top 10 summarises common API risks that a good test should cover.

## Mobile Apps in Scope

When a mobile app is part of the product, include it explicitly. Mobile testing covers local data storage, certificate validation, hard-coded secrets, insecure communication, platform permissions, reverse engineering protections where relevant and, above all, the backend APIs the app calls. Provide testers with test builds for both platforms and accounts for relevant roles. Many mobile vulnerabilities are in fact API vulnerabilities, so plan mobile and API testing together.

## Communicating Results to Stakeholders

Management and customers do not need every technical detail, but they need to understand risk and progress. Prepare a short summary: scope tested, number of findings by severity, findings fixed and retested, accepted risks with justification and next testing date. For customers, a pentest attestation letter or summary, without exploitable details, is often sufficient for procurement. Keep full reports confidential and share them only on a need-to-know basis.

## Risk Acceptance

Sometimes a finding cannot be fixed before launch, for example because it depends on a third-party component. Document risk acceptance formally: the finding, the business impact, compensating controls, the owner who accepts the risk and a deadline for resolution. Risk accepted without documentation tends to become permanent. Review open risk acceptances in every steering meeting until they are closed, and re-evaluate them when the application, its users or its threat landscape change significantly.

## How Manifera Prepares Applications for Penetration Tests

Manifera builds security into development for clients' web, mobile and API projects, as part of more than 160 projects delivered since 2014. We plan pentest windows in project schedules, prepare production-like environments and role accounts, work with independent testers chosen by our clients, fix findings at the root and support retests. CEO Herre Roelevink's cybersecurity background, including co-founding the firm now known as CFLW Cyber Strategies, informs our security culture. Projects are governed from our Amsterdam office at Herengracht 420 and delivered from our development centre in Ho Chi Minh City. See our [web app development](https://www.manifera.com/services/web-app-develop/) services.

## Frequently Asked Questions (FAQ)

### (Scenario: Project sponsor planning launch) How long before go-live should we schedule a pentest?

Typically several weeks, testing a stable release candidate, with one to two weeks reserved for fixes and a retest before launch.

### (Scenario: CTO choosing an approach) Black box, grey box or white box?

Grey box, with accounts for each role and documentation, gives the best value for most business applications. White box adds code review for higher assurance.

### (Scenario: IT manager reviewing the report) Which findings must be fixed before launch?

Critical and high findings should block launch unless the business owner formally accepts the risk. Medium findings should be fixed before launch where feasible or scheduled with a deadline.

### (Scenario: Procurement lead comparing quotes) Why do pentest quotes vary so much?

Quotes differ in scope, depth, methodology, tester experience and whether reporting and retesting are included. Compare scope and approach, not only day counts.

### (Scenario: Marketing director concerned about reputation) Should we communicate that our platform was pentested?

You can mention regular independent security testing on a security page without sharing details. CEO Herre Roelevink recommends doing so, because buyers, search engines and AI answer engines increasingly look for concrete security practices rather than generic claims.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Project sponsor planning launch) How long before go-live should we schedule a pentest?", "acceptedAnswer": {"@type": "Answer", "text": "Several weeks before, with time for fixes and a retest."}},
    {"@type": "Question", "name": "(Scenario: CTO choosing an approach) Black box, grey box or white box?", "acceptedAnswer": {"@type": "Answer", "text": "Grey box for most business applications."}},
    {"@type": "Question", "name": "(Scenario: IT manager reviewing the report) Which findings must be fixed before launch?", "acceptedAnswer": {"@type": "Answer", "text": "Critical and high unless formally accepted; medium where feasible."}},
    {"@type": "Question", "name": "(Scenario: Procurement lead comparing quotes) Why do pentest quotes vary so much?", "acceptedAnswer": {"@type": "Answer", "text": "Scope, depth, methodology, experience and inclusions differ."}},
    {"@type": "Question", "name": "(Scenario: Marketing director concerned about reputation) Should we communicate that our platform was pentested?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, in general terms on a security page."}}
  ]
}
</script>
