---
title: "Security Champions Program: Scaling Application Security Through Your Development Teams"
keywords: "security champions program, application security culture, owasp security champions, devsecops teams, owasp samm"
buyer_stage: "Consideration"
target_persona: "CISO / Head of Engineering of a Software Organisation With a Small Security Team"
---

# Security Champions Program: Scaling Application Security Through Your Development Teams

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Security Champions Program: Scaling Application Security Through Your Development Teams",
  "description": "A practical guide to building a security champions program: why central security teams cannot review everything, what security champions do and do not do, the ten principles of the OWASP Security Champions Guide, selecting and training champions, activities and rituals, connecting the program to OWASP SAMM practices, measuring maturity and impact, distributed and outsourced teams, pitfalls and a step-by-step launch plan.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-17",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/security-champions-program"},
  "about": [{"@type": "Thing", "name": "Security champions"}, {"@type": "Thing", "name": "Application security"}, {"@type": "Thing", "name": "OWASP SAMM"}],
  "citation": [
    {"@type": "CreativeWork", "name": "OWASP Security Champions Guide", "url": "https://securitychampions.owasp.org/"},
    {"@type": "CreativeWork", "name": "OWASP Security Champions Guidebook project", "url": "https://owasp.org/www-project-security-champions-guidebook/"},
    {"@type": "CreativeWork", "name": "OWASP SAMM: The Model", "url": "https://owaspsamm.org/model/"},
    {"@type": "CreativeWork", "name": "OWASP SAMM", "url": "https://owaspsamm.org/"}
  ]
}
</script>

A Dutch fintech company has grown to fifteen development teams and around a hundred engineers. Its security team consists of three people. They review architecture designs, triage scanner findings, answer questions from developers, prepare audits and handle incidents. Reviews take weeks to schedule, scanner findings pile up unread and teams increasingly ship without involving security at all, because waiting is not an option. The CISO knows hiring ten more security engineers is unrealistic. The alternative is to build security knowledge into the teams themselves through a security champions program.

Security champions are developers, testers or other team members who take on a security role within their team, supported by the central security team. Done well, a champions program multiplies the reach of a small security team. Done badly, it becomes a list of names with no impact. This guide explains how to build one that works, drawing on the OWASP Security Champions Guide and the OWASP SAMM maturity model.

## Key Takeaways

- **A central security team cannot review everything**; security must be built into teams' daily work.
- **Security champions are team members with a security focus**, not security gatekeepers or full-time security staff.
- **The OWASP Security Champions Guide** offers ten principles, from a clear vision and management support to rewarding responsibility and anticipating personnel changes.
- **Champions need time, training and community**; without allocated time, programs fade.
- **Connect champion activities to concrete practices**, such as threat modelling, secure code review and triaging findings, mapped to OWASP SAMM.
- **Measure outcomes**, not just the number of champions: findings fixed, time to remediate, security issues caught early.
- **Distributed and outsourced teams benefit especially**, because champions bring security knowledge to every location.

## Why Central Security Teams Do Not Scale

In many organisations, the ratio of developers to security specialists is large. A central team that reviews every design and code change becomes a bottleneck, and teams learn to work around it. The result is late discovery of issues, friction between security and development, and a security team busy with reactive work.

Shifting security left, into design and development, requires knowledge inside the teams. Training everyone deeply is unrealistic; giving each team a person with extra knowledge, time and a direct line to the security team is achievable.

## What Security Champions Do

Typical responsibilities:

- Raising security questions during refinement and design, such as "how do we authenticate this API?" or "what data are we storing?"
- Facilitating lightweight threat modelling for new features.
- Reviewing security-relevant code changes and helping colleagues with secure patterns.
- Triaging findings from scanners and penetration tests for their team.
- Being the first point of contact for the security team and passing on news, standards and lessons learned.
- Escalating issues that need specialist attention.

What champions do not do: take sole responsibility for their team's security, approve every change or replace the security team. Security remains a team responsibility; the champion is a catalyst.

## The OWASP Security Champions Guide

OWASP's Security Champions Guide project aims to provide an open-source, vendor-neutral guidebook for building and improving champion programs, designed so organisations can pick the elements that fit them. Its principles are:

| Principle | What it means in practice |
|---|---|
| 1. Be passionate about security | Select people with genuine interest, not reluctant volunteers |
| 2. Start with a clear vision for your program | Define goals, scope and what success looks like |
| 3. Secure management support | Leadership endorses the program and protects champions' time |
| 4. Nominate a dedicated captain | Someone owns and drives the program |
| 5. Trust your champions | Give them autonomy and decision-making room |
| 6. Create a community | Regular meetings, shared channels, peer learning |
| 7. Promote knowledge sharing | Champions share lessons across teams |
| 8. Reward responsibility | Recognise contributions in reviews, careers and visibility |
| 9. Invest in your champions | Training, conferences, certifications and tooling |
| 10. Anticipate personnel changes | Plan for champions leaving or rotating |

The guide also provides artefacts and a maturity model to help programs grow over time.

## Defining the Vision

Before nominating anyone, answer:

- What problems should the program solve, such as late discovery of vulnerabilities, slow reviews or unread scanner findings?
- Which teams are in scope, including external or offshore teams?
- How much time will champions get, for example a fixed share of their week?
- What decisions can champions make themselves, and when must they involve the security team?
- How will success be measured?

Write this down in a short charter and get it endorsed by engineering leadership. Without management support, the second principle in practice, champions will lose their security time to delivery pressure.

## Selecting Champions

Good champions are respected by their team, curious about security and good communicators. Seniority helps but is not required; an enthusiastic mid-level developer often makes a better champion than a reluctant architect. Prefer volunteers nominated with their manager's agreement. Aim for one champion per team, with a backup in larger teams, which also addresses the tenth principle about personnel changes.

## Training and Development

Champions need more knowledge than average team members:

- Secure coding for the languages and frameworks the team uses.
- Common vulnerability classes and how they appear in the team's architecture.
- Threat modelling techniques suitable for quick use in refinement.
- Use of the organisation's security tools: scanners, secret detection, dependency checks.
- The organisation's security standards, incident procedures and escalation paths.

Combine formal training with hands-on activities: capture-the-flag exercises, reviewing real findings together and pairing with security engineers on design reviews.

## Activities and Rituals

A champions program lives through regular activities:

| Activity | Frequency | Purpose |
|---|---|---|
| Champions community meeting | Every two to four weeks | Share news, lessons, tool updates, Q&A |
| Threat modelling in refinement | Per relevant feature | Identify risks early |
| Findings triage | Weekly | Keep scanner backlogs under control |
| Security office hours | Weekly | Champions bring questions to specialists |
| Internal workshops | Quarterly | Deepen knowledge on chosen topics |
| Post-incident learning | After incidents | Spread lessons across teams |

Keep a shared channel for quick questions and a knowledge base with patterns, checklists and examples.

## Connecting to OWASP SAMM

OWASP SAMM, the Software Assurance Maturity Model, defines five business functions and fifteen security practices to help organisations assess and improve their software security posture:

| Business function | Security practices |
|---|---|
| Governance | Strategy and metrics, policy and compliance, education and guidance |
| Design | Threat assessment, security requirements, secure architecture |
| Implementation | Secure build, secure deployment, defect management |
| Verification | Architecture assessment, requirements-driven testing, security testing |
| Operations | Incident management, environment management, operational management |

A champions program directly supports several practices: education and guidance, threat assessment, security requirements, defect management and security testing. Using SAMM to assess the starting point and track maturity gives the program a structured roadmap and a way to report progress to leadership. The SAMM project also publishes guidance on topics such as the EU Cyber Resilience Act, which is relevant for companies placing software products on the European market.

## A Champion's Week in Practice

To make the role tangible, describe what a typical week looks like. For example:

- **Monday**: review the new findings from scanners and dependency checks with the team lead and create tickets for real issues.
- **During refinement**: ask security questions about new stories touching authentication, payments or personal data, and run a short threat modelling session where needed.
- **During code review**: pay extra attention to security-relevant changes, such as input handling, authorisation checks and secrets.
- **Weekly office hours**: bring open questions to the security team.
- **Every other week**: join the champions community meeting and pass relevant news to the team.

Writing this down helps champions and managers agree on expectations and makes the time investment explicit.

## Threat Modelling That Fits Into Refinement

Full threat modelling workshops are valuable for major designs, but most features need something lighter. Champions can use a few guiding questions in refinement: What are we building? What can go wrong? What are we going to do about it? Did we do a good job? Applied to a feature such as "export invoices as PDF", this quickly surfaces questions about authorisation, data leakage and denial of service. Recording the outcome in the ticket creates evidence of design-time security thinking without heavy documentation.

## Tooling That Supports Champions

Champions are more effective when tools do the repetitive work:

| Tool type | How it helps champions |
|---|---|
| Static analysis in pull requests | Flags common coding issues where developers work |
| Dependency and container scanning | Surfaces vulnerable components automatically |
| Secret detection | Prevents credentials from entering repositories |
| Security dashboards per team | Gives champions an overview of their team's backlog |
| Knowledge base with patterns | Provides reusable answers to recurring questions |

Champions should have a say in tool selection and configuration, because they experience false positives and noise first.

## Onboarding New Champions

Turnover is inevitable, which the guide anticipates in its tenth principle. Create an onboarding package: the charter, a summary of the team's systems and risks, access to tools and channels, the training curriculum and a buddy from the existing champion community. A short handover between outgoing and incoming champions keeps knowledge about open findings and ongoing threat models within the team.

## Measuring Impact

Avoid vanity metrics such as the number of champions or meetings. Better indicators:

- Time to remediate vulnerabilities, by severity.
- Size and age of scanner finding backlogs per team.
- Share of features with a documented threat model.
- Security issues found in design or code review versus in penetration tests or production.
- Champion retention and engagement.
- SAMM maturity scores over time.

Report these to leadership regularly, so the program's value is visible and its time allocation protected.

## Rewarding Champions

Champion work competes with delivery work and is often invisible. Recognition matters:

- Include champion contributions in performance reviews and career frameworks.
- Fund training, certifications and conference visits.
- Give public recognition for notable contributions, such as preventing a vulnerability.
- Involve champions in decisions about security tools and standards.

These measures follow the guide's principles of rewarding responsibility and investing in champions.

## Distributed and Outsourced Teams

When development is spread across locations or partners, such as product teams in Amsterdam and engineering teams in Ho Chi Minh City, security knowledge must travel too. Champions in every team and location ensure security is discussed in local language and context, and community meetings scheduled in overlapping hours connect them. Contracts with development partners can include participation in the champions program, so external teams follow the same practices and escalation paths as internal ones.

## Common Pitfalls

- Nominating champions without giving them time.
- Treating champions as the people to blame when something goes wrong.
- Running the program without a captain, so it slowly fades.
- Focusing on meetings rather than concrete activities in teams.
- No training budget, so champions are not better equipped than their colleagues.
- Ignoring champion turnover until a team is left without one.

## A Launch Plan

1. **Assess** the current state with SAMM or a lighter questionnaire.
2. **Write the charter** with vision, scope, time allocation and success measures.
3. **Secure leadership endorsement**.
4. **Appoint a captain** from the security team.
5. **Recruit champions** with manager agreement, one per team.
6. **Run kick-off training** and set up community rituals.
7. **Start with two concrete activities**, such as findings triage and threat modelling in refinement.
8. **Measure and report** after three and six months, then expand activities.

## A Worked Example: Three Security Engineers, Fifteen Teams

Return to the fintech company. The CISO writes a charter: reduce scanner backlogs, catch design issues earlier and shorten review queues. Leadership agrees that champions spend part of each week on security. One security engineer becomes the captain. Fifteen champions are recruited, including from the company's offshore teams, and complete secure coding and threat modelling training. Every team adopts weekly findings triage and lightweight threat modelling for features touching payments or personal data. After six months, scanner backlogs have shrunk considerably, more issues are found in design than in penetration tests, and the security team spends its time on architecture and incidents instead of chasing tickets.

## Common Mistakes

- Launching without management support and allocated time.
- Choosing reluctant champions.
- Measuring activity instead of outcomes.
- Leaving offshore and partner teams out of the program.
- Not planning for champions who change roles.
- Expecting champions to replace specialist security work.

## How Manifera Builds Secure Software

Manifera builds software with security embedded in its teams: champions within our development teams, secure coding practices, threat modelling, dependency and code scanning in pipelines, and participation in clients' security programs and audits. Our engineers in Ho Chi Minh City work this way, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [offshore software development services](https://www.manifera.com/services/offshore-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CISO) How many security champions do we need?

Typically one per development team, with a backup in larger teams so the program survives personnel changes.

### (Scenario: Developer) How much time does being a champion take?

It depends on the charter, but champions need a fixed, protected share of their time, otherwise delivery pressure takes over.

### (Scenario: Engineering manager) Will champions slow down my team?

They should speed it up by catching issues early and reducing waiting for the central security team.

### (Scenario: Head of engineering) How do we measure success?

Track remediation times, finding backlogs, issues found in design versus later, threat model coverage and SAMM maturity.

### (Scenario: Procurement lead) Should outsourced teams have champions too?

Yes. Include partner teams in the program so security practices are consistent across all locations.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CISO) How many security champions do we need?", "acceptedAnswer": {"@type": "Answer", "text": "Usually one per team, plus backups."}},
    {"@type": "Question", "name": "(Scenario: Developer) How much time does being a champion take?", "acceptedAnswer": {"@type": "Answer", "text": "A fixed, protected share agreed in the charter."}},
    {"@type": "Question", "name": "(Scenario: Engineering manager) Will champions slow down my team?", "acceptedAnswer": {"@type": "Answer", "text": "They should speed it up by catching issues early."}},
    {"@type": "Question", "name": "(Scenario: Head of engineering) How do we measure success?", "acceptedAnswer": {"@type": "Answer", "text": "Remediation times, backlogs, early findings and SAMM maturity."}},
    {"@type": "Question", "name": "(Scenario: Procurement lead) Should outsourced teams have champions too?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, for consistent security practices."}}
  ]
}
</script>
