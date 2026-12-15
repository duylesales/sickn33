---
title: "NIST SSDF Explained: Applying the Secure Software Development Framework in Practice"
keywords: "nist ssdf, secure software development framework, nist sp 800-218, secure sdlc, software supply chain security"
buyer_stage: "Consideration"
target_persona: "CTO / Head of Engineering of a Software Company Selling to Enterprise, Government or Regulated Customers"
---

# NIST SSDF Explained: Applying the Secure Software Development Framework in Practice

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "NIST SSDF Explained: Applying the Secure Software Development Framework in Practice",
  "description": "A practical guide to the NIST Secure Software Development Framework (SSDF) defined in SP 800-218: the four practice groups Prepare the Organization, Protect the Software, Produce Well-Secured Software and Respond to Vulnerabilities, how practices, tasks, examples and references fit together, what changed in version 1.1, Community Profiles such as SP 800-218A for generative AI, how to run a gap assessment, how to embed the practices in a CI/CD pipeline, how to use the SSDF in procurement and supplier conversations, and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-17",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/nist-ssdf-secure-software-development"},
  "about": [{"@type": "Thing", "name": "Secure Software Development Framework"}, {"@type": "Thing", "name": "NIST SP 800-218"}, {"@type": "Thing", "name": "Secure software development life cycle"}],
  "citation": [
    {"@type": "CreativeWork", "name": "NIST CSRC: Secure Software Development Framework (SSDF) project", "url": "https://csrc.nist.gov/projects/ssdf"},
    {"@type": "CreativeWork", "name": "NIST SP 800-218: Secure Software Development Framework (SSDF) Version 1.1", "url": "https://csrc.nist.gov/pubs/sp/800/218/final"},
    {"@type": "CreativeWork", "name": "OWASP SAMM: The Model", "url": "https://owaspsamm.org/model/"}
  ]
}
</script>

A Dutch software company sells a document management platform to municipalities, insurers and a growing number of international enterprise customers. Every large tender now contains a security questionnaire, and recently several prospects asked a new question: "Do you follow a recognised secure software development framework, such as the NIST SSDF?" The engineering team does many of the right things, such as code review, dependency scanning and penetration tests before major releases, but it cannot show how these activities fit together, which gaps remain or how vulnerabilities reported by customers are handled. The CTO wants a structured answer that is more than a list of tools.

The NIST Secure Software Development Framework (SSDF) offers exactly that structure. It describes a core set of high-level secure development practices that can be added to any development life cycle, whether waterfall, agile or DevOps. This guide explains what the SSDF contains, how to assess your organisation against it and how to make the practices part of everyday engineering rather than a compliance exercise.

## Key Takeaways

- **The SSDF is a set of high-level secure software development practices** that can be integrated into each SDLC implementation, according to NIST SP 800-218.
- **Practices are organised into four groups**: Prepare the Organization (PO), Protect the Software (PS), Produce Well-Secured Software (PW) and Respond to Vulnerabilities (RV).
- **Each practice has tasks, notional implementation examples and references** to established secure development documents.
- **The practices are outcome-based**, not a checklist: you compare current outcomes with the practices to find gaps.
- **SSDF version 1.1 is defined in SP 800-218**, which replaced the 2020 white paper that defined version 1.0.
- **The SSDF gives producers and acquirers a common vocabulary**, which makes it useful in procurement and supplier communication.
- **Automation is an important factor** when deciding how to implement practices, especially for organisations that release often.

## What the SSDF Is and Where It Comes From

NIST explains on its SSDF project page that few software development life cycle models explicitly address software security in detail, so secure development practices usually need to be added to whatever model an organisation uses. The SSDF is that addition: a core set of high-level practices based on established secure software development documents from organisations such as BSA, OWASP and SAFECode.

According to the abstract of SP 800-218, following these practices should help software producers reduce the number of vulnerabilities in released software, mitigate the potential impact of exploitation of undetected or unaddressed vulnerabilities and address the root causes of vulnerabilities to prevent recurrence. The publication was released in February 2022 and supersedes the earlier cybersecurity white paper from April 2020.

The SSDF is deliberately not tied to a methodology or a toolset. It does not tell you to use a particular scanner or branching strategy. Instead, it describes outcomes, such as protecting code from unauthorised access or identifying and confirming vulnerabilities on an ongoing basis, and leaves the implementation to the organisation.

## The Four Practice Groups

The SSDF project page defines the four groups as follows:

| Group | Purpose |
|---|---|
| Prepare the Organization (PO) | Ensure that people, processes and technology are prepared to perform secure software development, at organisation level and in some cases for individual groups or projects |
| Protect the Software (PS) | Protect all components of the software from tampering and unauthorised access |
| Produce Well-Secured Software (PW) | Produce well-secured software with minimal security vulnerabilities in its releases |
| Respond to Vulnerabilities (RV) | Identify residual vulnerabilities in releases, respond appropriately and prevent similar vulnerabilities in the future |

The groups map naturally to questions customers ask. PO covers roles, training, requirements and secure development environments. PS covers source code protection, integrity verification and archiving releases. PW covers design, threat modelling, secure coding, reuse of well-secured components, code review, testing and secure configuration. RV covers vulnerability intake, analysis, remediation and root cause analysis.

## How a Practice Is Structured

Every SSDF practice is described with the same elements, as listed on the NIST project page:

| Element | What it contains |
|---|---|
| Practice | A name, a unique identifier and a brief explanation of what the practice is and why it is beneficial |
| Task | An action that may be needed to perform the practice |
| Notional Implementation Example | Examples of tools, processes or methods that could help implement a task; none are required |
| Reference | Pointers to established secure development documents mapped to the task |

This structure is useful in two ways. The tasks give engineering teams concrete actions, and the references show how a task relates to frameworks you may already use, such as OWASP SAMM or ISO standards. NIST stresses that no examples or combination of examples are required and that the stated examples are not the only options.

## What Changed in Version 1.1

The SSDF project page summarises the most noteworthy changes from the original white paper to version 1.1. Among them:

- A new practice, PO.5, "Implement and Maintain Secure Environments for Software Development".
- A new task, PO.1.2, on documenting security requirements for organisation-developed software.
- A new task, PS.3.2, on collecting and sharing provenance data for all components of software releases.
- A new task, PW.1.2, on tracking software security requirements, risks and design decisions.
- Numerous additional notional implementation examples suggested in public comments.
- An appendix mapping clauses of US Executive Order 14028 Section 4e to SSDF practices and tasks.

The additions reflect a shift in attention towards the software supply chain: secure build environments and provenance data matter as much as secure code.

## Community Profiles and Generative AI

An SSDF Community Profile is a baseline of SSDF practices and tasks enhanced for a particular use case. A profile may add recommendations, considerations and notes. NIST has finalised SP 800-218A, Secure Software Development Practices for Generative AI and Dual-Use Foundation Models: An SSDF Community Profile, which augments SP 800-218 with practices and tasks for AI model development.

For organisations building AI features, this is a signal that secure development expectations now extend to model training data, model weights and the pipelines that produce them, not only to application code.

## Why European Companies Should Care

The SSDF is a US publication, so why would a Dutch software company use it? There are several practical reasons:

- **International customers ask for it.** Enterprise and public sector buyers, especially those with US operations, increasingly reference the SSDF in questionnaires.
- **It is free and well-structured.** The practices, tasks and references are published openly, including a spreadsheet version of the table.
- **It maps to other frameworks.** The references help you connect SSDF tasks to standards you already work with.
- **It prepares you for European expectations.** EU legislation on the cybersecurity of products with digital elements is raising the bar for secure development and vulnerability handling, and the SSDF practice groups cover the same themes.

Using the SSDF does not replace European obligations, but it provides a clear, recognised vocabulary for describing what you do.

## Running a Gap Assessment

NIST describes SSDF use as comparing the outcomes an organisation currently achieves with the practices, revealing gaps, and creating an action plan that considers mission, business needs and risk management. A practical gap assessment looks like this:

1. **Download the SSDF table** and list every practice and task.
2. **Collect evidence** for each task: policies, pipeline configurations, tickets, review records and incident reports.
3. **Rate each task**, for example as not implemented, partially implemented or implemented, and note the evidence.
4. **Assess risk and effort** for each gap, considering cost, feasibility, applicability and automatability, which NIST names as factors.
5. **Prioritise** a roadmap of improvements for the next quarters.
6. **Repeat** the assessment periodically and track progress.

| Rating | Meaning | Example |
|---|---|---|
| Not implemented | No activity or evidence | No documented process for receiving vulnerability reports |
| Partially implemented | Activity exists but is inconsistent or undocumented | Code review happens, but security aspects are not checked consistently |
| Implemented | Activity is consistent, documented and evidenced | Dependency scanning runs on every pull request with tracked remediation |

Keep the assessment honest. An SSDF assessment that marks everything as implemented is useless to the team and unconvincing to customers.

## Turning Practices Into Engineering Habits

The SSDF is most effective when practices are embedded in the tools and rituals teams already use:

| Practice area | Where it lives in daily work |
|---|---|
| Security requirements (PO, PW) | Definition of done, story templates, acceptance criteria |
| Roles and training (PO) | Onboarding, security champions, secure coding training |
| Secure development environments (PO.5) | Hardened CI runners, access control on repositories and build systems |
| Protecting code and releases (PS) | Branch protection, signed commits or artefacts, release archives |
| Provenance (PS.3.2) | Software bills of materials generated in the build pipeline |
| Design and threat modelling (PW) | Refinement sessions, architecture decision records |
| Secure coding and review (PW) | Linters, static analysis in pull requests, review checklists |
| Testing (PW) | Automated security tests, dynamic scanning, penetration tests |
| Vulnerability response (RV) | Security contact, triage process, advisories, root cause analysis |

This mapping helps teams see the SSDF as a description of good engineering rather than an extra layer of bureaucracy.

## Embedding the SSDF in a CI/CD Pipeline

Because many tasks can be automated, the CI/CD pipeline is the natural place to implement and evidence a large part of the framework. A typical pipeline might include:

- **Pre-commit and pull request checks**: secret detection, linting and static analysis.
- **Dependency analysis**: identifying vulnerable or unapproved open source components.
- **Build integrity**: builds in isolated, ephemeral environments with restricted credentials.
- **SBOM generation**: a software bill of materials for each release as provenance data.
- **Artefact signing**: signatures that allow consumers to verify integrity.
- **Security testing**: automated tests for authentication and authorisation, plus dynamic scanning on test environments.
- **Release gates**: rules that block releases with unresolved critical findings, with documented exceptions.

Each step produces logs and reports that serve as evidence during assessments and customer audits. That evidence is far more convincing than a policy document alone.

## Vulnerability Response: The Group Many Teams Neglect

Teams often invest in tools for finding vulnerabilities before release but have no clear process for vulnerabilities discovered afterwards. The RV group addresses this. In practice, it means:

- A published security contact and a vulnerability disclosure policy.
- A triage process with severity criteria and target response times.
- Coordination with affected customers, including advisories.
- Root cause analysis that leads to improvements in practices or tooling, so the same class of vulnerability does not recur.

Root cause analysis is the most valuable and the most neglected part. If several injection issues are reported, the real fix may be a safer data access library or a lint rule, not just patching each instance.

## Roles and Responsibilities

The SSDF expects organisations to define roles and responsibilities for secure development. A lightweight model works for most mid-sized software companies:

| Role | Responsibilities |
|---|---|
| CTO or head of engineering | Owns the secure development policy and the improvement roadmap |
| Security lead | Maintains the SSDF assessment, coordinates vulnerability response, supports teams |
| Security champions | Bring security into refinement, review and team rituals |
| Developers | Apply secure coding practices, fix findings, participate in threat modelling |
| Product owners | Prioritise security requirements and remediation in the backlog |
| Platform team | Secures build environments, pipelines and secrets management |

Without explicit ownership, SSDF tasks fall between teams, especially tasks around environments and vulnerability response.

## Using the SSDF in Procurement and Supplier Conversations

Because the SSDF provides a common vocabulary, both producers and acquirers can use it in procurement. As a producer, you can structure your answers to security questionnaires around the four groups, referencing evidence for each. As an acquirer of software or development services, you can ask suppliers how they implement specific practices, rather than accepting generic statements.

This applies to outsourcing too. If you work with an external development partner, agree on which SSDF practices the partner performs, which you perform and how evidence is shared. For example, the partner may run static analysis and dependency scanning in pull requests, while you own the vulnerability disclosure policy and customer communication.

## Combining the SSDF With OWASP SAMM

The SSDF describes what outcomes to achieve; maturity models help you plan how to grow. OWASP SAMM describes itself as a model with business functions and security practices, each with maturity levels. Many organisations use the SSDF as the reference for customer-facing statements and SAMM for internal improvement planning, mapping SAMM activities to SSDF tasks where useful.

| Aspect | NIST SSDF | OWASP SAMM |
|---|---|---|
| Nature | Set of outcome-based practices and tasks | Maturity model with levels per practice |
| Strength | Common vocabulary, recognised by buyers | Roadmap planning and measuring maturity growth |
| Typical use | Questionnaires, procurement, gap assessment | Internal improvement programmes |

## A Worked Example: From Questionnaire Panic to Structured Evidence

Return to the document management company. The security lead downloads the SSDF table and runs a two-week gap assessment with team leads. The results show strong coverage in parts of PW, such as code review and dependency scanning, but gaps in PO.5 (build runners shared with test workloads), PS.3.2 (no SBOMs), and RV (no published disclosure policy and no root cause analysis).

The roadmap for the next two quarters adds ephemeral, isolated build runners, SBOM generation and artefact signing in the pipeline, a security.txt file and disclosure policy, a triage process with severity criteria and a monthly root cause review. Security champions bring threat modelling into refinement for features touching authentication and document sharing. When the next tender arrives, the CTO answers the SSDF question with a short summary per practice group, backed by pipeline reports and process documents. The prospect's security team moves on to the next question quickly.

## Common Mistakes

- Treating the SSDF as a checklist instead of an outcome-based framework.
- Claiming full compliance without evidence for each task.
- Focusing only on PW and neglecting environments, provenance and vulnerability response.
- Buying tools before deciding which outcomes they must support.
- Running a one-off assessment and never repeating it.
- Leaving responsibilities between internal teams and external partners undefined.
- Ignoring the SP 800-218A profile when building AI features.

## How Manifera Builds Secure Software

Manifera builds software with secure development practices embedded in the delivery process: security requirements in the definition of done, static analysis and dependency scanning in pull requests, secured pipelines, SBOM generation, threat modelling for sensitive features and clear vulnerability handling agreements with clients. We can support SSDF gap assessments and align responsibilities between your team and ours. Our engineers in Ho Chi Minh City build and maintain these systems, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO) Is the NIST SSDF a certification?

No. It is a set of recommended practices. You can assess yourself against it and describe your implementation, but there is no SSDF certificate in the way there is for some ISO standards.

### (Scenario: Security lead) Where do we start with an SSDF assessment?

Download the SSDF table from NIST, collect evidence per task with team leads, rate each task honestly and prioritise gaps by risk and effort.

### (Scenario: Head of engineering) Do we need to implement every task?

Not necessarily. NIST advises considering risk, cost, feasibility and applicability when deciding which practices to use and how much effort to devote to each.

### (Scenario: Procurement officer) How can we use the SSDF when selecting a software supplier?

Ask suppliers how they implement specific practices in each of the four groups and request evidence, such as pipeline reports and vulnerability handling procedures.

### (Scenario: AI product manager) Does the SSDF cover AI development?

NIST has published SP 800-218A, an SSDF Community Profile that adds practices and tasks for generative AI and dual-use foundation models.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO) Is the NIST SSDF a certification?", "acceptedAnswer": {"@type": "Answer", "text": "No. It is a set of recommended practices you can assess yourself against; there is no SSDF certificate."}},
    {"@type": "Question", "name": "(Scenario: Security lead) Where do we start with an SSDF assessment?", "acceptedAnswer": {"@type": "Answer", "text": "Download the SSDF table, collect evidence per task, rate each task honestly and prioritise gaps."}},
    {"@type": "Question", "name": "(Scenario: Head of engineering) Do we need to implement every task?", "acceptedAnswer": {"@type": "Answer", "text": "Not necessarily; consider risk, cost, feasibility and applicability."}},
    {"@type": "Question", "name": "(Scenario: Procurement officer) How can we use the SSDF when selecting a software supplier?", "acceptedAnswer": {"@type": "Answer", "text": "Ask how suppliers implement practices in each group and request evidence."}},
    {"@type": "Question", "name": "(Scenario: AI product manager) Does the SSDF cover AI development?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through the SP 800-218A Community Profile for generative AI and dual-use foundation models."}}
  ]
}
</script>
