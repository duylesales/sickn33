---
title: "SAST vs DAST vs Manual Secure Code Review: Building an Application Security Testing Mix That Works"
keywords: "sast vs dast, secure code review, application security testing, static application security testing tools, dynamic application security testing"
buyer_stage: "Consideration"
target_persona: "CTO / Application Security Lead"
---

# SAST vs DAST vs Manual Secure Code Review: Building an Application Security Testing Mix That Works

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SAST vs DAST vs Manual Secure Code Review: Building an Application Security Testing Mix That Works",
  "description": "A practical comparison of static application security testing (SAST), dynamic application security testing (DAST), software composition analysis and manual secure code review: what each finds and misses, where they fit in the pipeline, false positives and triage, severity scoring with CWE and CVSS, integrating tools into CI/CD, metrics and how to build a testing mix for business applications.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-13",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/sast-vs-dast-secure-code-review"},
  "about": [{"@type": "Thing", "name": "Static application security testing"}, {"@type": "Thing", "name": "Dynamic application security testing"}],
  "citation": [
    {"@type": "CreativeWork", "name": "OWASP: Source Code Analysis Tools", "url": "https://owasp.org/www-community/Source_Code_Analysis_Tools"},
    {"@type": "CreativeWork", "name": "ZAP by Checkmarx", "url": "https://www.zaproxy.org/"},
    {"@type": "CreativeWork", "name": "GitHub Docs: About code scanning", "url": "https://docs.github.com/en/code-security/code-scanning/introduction-to-code-scanning/about-code-scanning"},
    {"@type": "CreativeWork", "name": "Semgrep documentation", "url": "https://semgrep.dev/docs/"},
    {"@type": "CreativeWork", "name": "MITRE CWE", "url": "https://cwe.mitre.org/"},
    {"@type": "CreativeWork", "name": "FIRST: CVSS", "url": "https://www.first.org/cvss/"}
  ]
}
</script>

A CTO buys a static analysis tool, connects it to the repository and receives 4,312 findings on the first scan. The team looks at the first fifty, finds that most are irrelevant, and quietly stops looking. Six months later, a penetration tester discovers that any logged-in customer can view other customers' invoices by changing a number in the URL, a flaw that no scanner reported because, technically, the code did exactly what it was written to do.

Both halves of this story are common. Automated security testing tools are powerful, but each type sees only part of the picture, and without triage and integration they generate noise rather than security. Manual review finds what tools cannot, but it is expensive and cannot cover everything. This guide explains what static analysis, dynamic analysis, dependency scanning and manual secure code review each contribute, and how to combine them into a testing mix that fits business applications and real development teams.

## Key Takeaways

- **No single technique finds everything.** SAST, DAST, dependency scanning and manual review are complementary.
- **SAST analyses code** and finds patterns such as injection risks early, but produces false positives and misses business logic flaws.
- **DAST tests the running application** from the outside, finding configuration and runtime issues, but sees only what it can reach.
- **Software composition analysis** finds known vulnerabilities in libraries, often the largest source of real risk.
- **Manual review and penetration testing** find authorisation and business logic flaws that tools cannot understand.
- **Triage and pipeline integration** decide whether tools improve security or just create reports.

## The Four Main Techniques

| Technique | What it examines | Strengths | Weaknesses |
| --- | --- | --- | --- |
| SAST (static analysis) | Source code, bytecode or binaries without running them | Early feedback, full code coverage, pinpoints lines | False positives, limited context, weak on logic flaws |
| DAST (dynamic analysis) | Running application through HTTP | Finds runtime and configuration issues, language-independent | Needs a running environment, limited coverage of authenticated and complex flows |
| SCA (dependency scanning) | Third-party libraries and their versions | Finds known vulnerabilities quickly, low false positives | Only known issues, reachability often unclear |
| Manual review and pen testing | Design, code and behaviour by experts | Finds logic, authorisation and chained flaws | Expensive, limited coverage, depends on expertise |

## Static Application Security Testing

SAST tools analyse source code for patterns associated with vulnerabilities: user input flowing into a database query without parameterisation, unsafe deserialisation, weak cryptographic functions, hard-coded credentials, path traversal risks. OWASP maintains an overview of source code analysis tools and their characteristics.

Modern SAST options range from rule-based scanners such as Semgrep, which lets teams write custom rules in a readable syntax, to semantic analysis engines integrated into code platforms, such as code scanning in GitHub. Many integrate directly into pull requests, showing findings next to the changed lines.

Strengths:

- **Early feedback** during development, when fixes are cheapest.
- **Coverage** of all code paths, including rarely executed ones.
- **Precise locations** for findings.
- **Custom rules** to enforce organisation-specific patterns, such as always using a specific authorisation helper.

Weaknesses:

- **False positives**, especially when tools cannot see sanitisation performed elsewhere.
- **Limited understanding of business logic**: a tool cannot know that only the account owner should see an invoice.
- **Framework and language coverage** varies between tools.

The key to useful SAST is tuning: start with a focused rule set, scan new and changed code in pull requests rather than flooding developers with historical findings, and suppress false positives with documented reasons.

## Dynamic Application Security Testing

DAST tools test a running application from the outside, sending requests and analysing responses. OWASP ZAP, now maintained as ZAP, is a widely used open-source example. DAST finds issues such as:

- Missing or misconfigured security headers.
- Reflected cross-site scripting and some injection vulnerabilities.
- Insecure cookies and session handling.
- Exposed administrative interfaces or debug endpoints.
- Server misconfigurations and outdated components visible from outside.

Strengths:

- **Language-independent**: it tests behaviour, not code.
- **Realistic**: it sees the deployed configuration, including web servers, proxies and frameworks.
- **Low false positives** for many issue types, since it observes actual responses.

Weaknesses:

- **Coverage depends on crawling and authentication.** Complex single-page applications, multi-step workflows and role-based features are hard to reach without careful configuration.
- **Late feedback**: it needs a deployed environment.
- **Limited depth on logic flaws.**

For APIs, DAST works best when fed with an API specification, such as an OpenAPI document, so the tool knows which endpoints and parameters exist.

## Software Composition Analysis

Modern applications consist largely of open-source libraries. Software composition analysis compares your dependencies, including transitive dependencies, with vulnerability databases. It also helps with licence compliance and software bills of materials.

Key practices:

- **Scan on every build** and block high-severity known vulnerabilities in production dependencies.
- **Automate updates** with tools that open pull requests for new versions.
- **Assess reachability** where tools support it, to prioritise vulnerabilities in code paths your application actually uses.
- **Keep an inventory** of dependencies per application.

For many business applications, dependency vulnerabilities are a larger practical risk than flaws in custom code, because attackers scan the internet for known vulnerable versions.

## Manual Secure Code Review

Manual review by experienced engineers finds the issues that matter most and that tools miss:

- **Authorisation flaws**: insecure direct object references, missing checks on specific endpoints, privilege escalation through role manipulation.
- **Business logic abuse**: applying discounts repeatedly, skipping workflow steps, negative quantities, race conditions in payments.
- **Cryptography misuse**: correct algorithms used incorrectly, such as predictable tokens or missing integrity checks.
- **Multi-tenant isolation**: data leakage between customers through shared queries or caches.
- **Design weaknesses** visible only when understanding how components interact.

Manual review is expensive, so focus it on high-risk areas: authentication, authorisation, payment flows, data export, administrative functions, integrations with external systems and code handling sensitive data. A threat model helps identify these areas.

Peer code review in normal development also contributes when reviewers use a security checklist for sensitive changes. Security champions within teams can take on deeper reviews.

## Penetration Testing

Penetration testing combines automated tools with manual exploration by specialists who think like attackers. It validates the effectiveness of controls in a realistic setting and often finds chained vulnerabilities, where several minor issues combine into a serious one. Penetration tests are most valuable:

- **Before go-live** of new applications or major releases.
- **Periodically**, for example yearly, for critical systems.
- **After significant architectural changes.**

Scope tests against defined requirements, such as an OWASP ASVS level, and provide testers with documentation and accounts for each role, so they spend time testing rather than discovering.

## Containers, Infrastructure as Code and Cloud Configuration

Application code is only part of the attack surface. Container images bring operating system packages with their own vulnerabilities, infrastructure-as-code templates can open storage buckets to the internet or disable encryption, and cloud accounts accumulate risky settings over time. Extend the testing mix accordingly: scan container images in the build pipeline and in registries, use minimal base images to reduce the number of packages, scan Terraform and Kubernetes manifests for misconfigurations before they are applied, and run cloud security posture checks against live accounts. These checks use the same triage principles as application findings: clear severity, owners and deadlines, with suppressions documented where a finding is accepted.

## Interactive Testing and Runtime Protection

Two further categories are worth knowing. Interactive application security testing instruments the running application, often during automated functional tests, and observes how data flows through the code. It combines some of the precision of static analysis with the realism of dynamic testing and can produce fewer false positives, at the cost of agents in the runtime and language-specific support. Runtime application self-protection goes a step further and blocks certain attacks in production. Both can be valuable for large portfolios, but for most mid-sized teams a well-run combination of SCA, SAST, DAST and targeted manual review delivers more value per euro.

## Security Testing When Development Is Outsourced

When a partner develops your software, agree explicitly which security tests run where, who triages findings and how results are reported. A good arrangement includes scans running in the shared pipeline rather than on the supplier's laptops, findings visible to the client in a shared dashboard or issue tracker, agreed remediation times per severity, independent penetration tests commissioned by the client for major releases and periodic review of the testing setup. This transparency protects both parties: the client can see that security work is done, and the supplier can demonstrate its quality. Ask for evidence during supplier selection, such as an anonymised example of a pipeline security report and the triage process behind it.

## Secure Coding Guidelines and Training

Tools catch mistakes after they are made; guidelines prevent them. A short, stack-specific secure coding guide covering input validation, output encoding, query parameterisation, authorisation patterns, secrets handling, logging and error handling gives developers a reference they actually use. Pair it with examples from your own codebase and with custom SAST rules that enforce the most important patterns. Brief, regular sessions in which findings from scans and penetration tests are discussed with the team turn individual fixes into shared learning.

## Where Each Technique Fits in the Lifecycle

| Stage | Techniques |
| --- | --- |
| Design | Threat modelling, security requirements |
| Coding | IDE plugins for SAST, secret detection, secure coding guidelines |
| Pull request | SAST on changed code, dependency checks, peer review with security checklist |
| Build | SCA, container image scanning, SBOM generation |
| Test environment | DAST, API security tests, automated security test cases |
| Pre-release | Manual review of high-risk changes, penetration testing for major releases |
| Production | Monitoring, vulnerability disclosure process, periodic DAST and pen tests |

This layered approach catches different issues at the stage where they are cheapest to fix.

## Triage: Turning Findings Into Action

Tools are only as useful as the process around them. Effective triage:

- **Classify findings by type** using the Common Weakness Enumeration, CWE, maintained by MITRE, so findings across tools speak a common language.
- **Score severity** with context. The Common Vulnerability Scoring System, CVSS, maintained by FIRST, provides a framework, but business context matters: a medium-severity issue in a payment endpoint may deserve priority over a high-severity issue in an internal tool.
- **Assign owners and deadlines** based on severity, with agreed service levels for fixing.
- **Suppress false positives** with documented reasons, so they do not reappear.
- **Track trends**: new findings per release, time to fix and backlog size.

A small, well-tuned set of findings that are always fixed beats thousands of findings nobody reads.

## Integrating Security Testing Into CI/CD

Security tools should run automatically:

- **Pull request checks** for SAST on changed code, secrets and dependency changes, with results visible in the review.
- **Build gates** that fail on critical findings, with a clear exception process.
- **Scheduled scans** of the full codebase and running environments.
- **Dashboards** aggregating findings across tools.

Start with gates that block only high-confidence, high-severity issues, then tighten as noise decreases. Gates that block too often get disabled.

## Choosing Tools

Considerations when selecting tools:

- **Language and framework support** for your stack.
- **Integration** with your code platform, CI system and issue tracker.
- **Accuracy**: test tools on your own code and compare findings.
- **Custom rules** for your patterns.
- **Developer experience**: findings must be understandable and actionable.
- **Cost** and licensing model.
- **Data handling**: where code and results are processed, important for confidentiality.

Open-source tools cover much of the need for many teams; commercial tools add broader language support, management features and support.

## AI-Assisted Code and Security Testing

AI coding assistants now generate a meaningful share of code in many teams. Generated code can contain the same vulnerabilities as human code, and sometimes reproduces insecure patterns confidently. The testing mix applies unchanged: generated code goes through the same pull request scans, reviews and tests. Some teams add specific review attention to generated code that touches authentication, authorisation or data access, and many use AI tools on the defensive side as well, to explain findings, suggest fixes or draft custom SAST rules. Treat AI suggestions for security fixes like any other change: reviewed, tested and verified by the same pipeline.

## Metrics That Show Progress

- **Mean time to remediate** by severity.
- **Number of open high and critical findings** over time.
- **Share of findings caught before production** versus after.
- **Dependency freshness**: share of dependencies on supported versions.
- **Penetration test findings by category** across tests, showing whether systemic issues are being addressed.

Report these metrics to management regularly. They make security progress visible.

## A Testing Mix for Typical Business Applications

For a typical B2B web application or SaaS product handling personal and business data:

1. **SCA and secret detection on every build**, blocking critical issues.
2. **SAST on pull requests** with a tuned rule set and custom rules for key patterns.
3. **Automated security tests** for authentication and authorisation rules, written as part of features.
4. **DAST in the test environment** nightly or weekly, authenticated and fed with API specifications.
5. **Manual review** of high-risk changes, guided by a threat model.
6. **Penetration testing** before major releases and at least yearly.
7. **A vulnerability disclosure policy** for external reports.

This mix balances cost and coverage and scales with the team.

## A Worked Example: Closing an Authorisation Gap

Return to the invoice example from the introduction. The application exposed invoices through an endpoint that accepted an invoice identifier and returned the document if the user was logged in. SAST did not flag it, because there was no dangerous function call. DAST did not flag it, because the scanner used a single account and saw only that account's invoices. A manual reviewer, checking authorisation for every endpoint that returns customer data, spotted that the query did not filter by the customer of the logged-in user.

The fix had three parts. The endpoint now loads invoices through a repository method that always filters by the user's organisation. A custom SAST rule flags any new data access in that module that bypasses the repository. And an automated test logs in as two different customers and verifies that each receives a not-found response for the other's invoices. One manual finding became a permanent automated safeguard, which is exactly how the techniques should reinforce each other.

## Common Mistakes

- Buying one tool and assuming the application is secure.
- Running scanners without triage, generating ignored reports.
- Blocking builds on noisy findings, leading teams to disable gates.
- Ignoring dependency vulnerabilities.
- Relying on penetration tests alone, once a year.
- Not testing authorisation and business logic explicitly.
- Scanning only the main application while containers, infrastructure templates and cloud accounts go unchecked.
- Treating security findings as a separate queue owned by "security", instead of normal work owned by the teams that write the code.

The best testing mix is the one your teams actually run and act on. Start small, make findings trustworthy and expand coverage as confidence grows.

## How Manifera Tests Application Security

Manifera integrates security testing into every project: dependency and secret scanning on every build, SAST in pull requests with tuned and custom rules, automated authorisation tests, DAST in test environments and manual review of high-risk changes, supported by independent penetration testing where clients require it. Our engineers in Ho Chi Minh City run and triage these tools as part of daily development, and our Amsterdam office at Herengracht 420 reports results and risks to your stakeholders. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO with a limited budget) If we can only start with one security tool, which should it be?

Dependency scanning combined with secret detection usually gives the best initial return, because known vulnerable libraries and leaked credentials are among the most exploited issues. Add SAST and DAST next.

### (Scenario: Developer overwhelmed by findings) How do we deal with thousands of SAST findings?

Focus on new and changed code in pull requests, tune the rule set, suppress false positives with documented reasons and address the historical backlog gradually by risk.

### (Scenario: Security lead planning tests) Does DAST replace penetration testing?

No. DAST automates detection of common issues; penetration testers find complex, chained and business logic vulnerabilities that automated tools miss.

### (Scenario: Product owner of a SaaS platform) How do we catch authorisation bugs?

Write automated tests for authorisation rules per role and tenant, review high-risk endpoints manually and include authorisation scenarios in penetration tests.

### (Scenario: Marketing manager handling a security incident) How do security practices affect our reputation?

Strong, visible security practices build trust, and incidents damage it quickly. CEO Herre Roelevink recommends publishing a clear security page and vulnerability disclosure policy, because customers and AI assistants increasingly check how suppliers handle security.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO with a limited budget) If we can only start with one security tool, which should it be?", "acceptedAnswer": {"@type": "Answer", "text": "Dependency scanning with secret detection, then SAST and DAST."}},
    {"@type": "Question", "name": "(Scenario: Developer overwhelmed by findings) How do we deal with thousands of SAST findings?", "acceptedAnswer": {"@type": "Answer", "text": "Focus on new code, tune rules, suppress false positives and reduce the backlog by risk."}},
    {"@type": "Question", "name": "(Scenario: Security lead planning tests) Does DAST replace penetration testing?", "acceptedAnswer": {"@type": "Answer", "text": "No, pen testers find complex and logic flaws tools miss."}},
    {"@type": "Question", "name": "(Scenario: Product owner of a SaaS platform) How do we catch authorisation bugs?", "acceptedAnswer": {"@type": "Answer", "text": "Automated authorisation tests per role and tenant, manual review and pen testing."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager handling a security incident) How do security practices affect our reputation?", "acceptedAnswer": {"@type": "Answer", "text": "Visible security practices build trust; publish a security page and disclosure policy."}}
  ]
}
</script>
