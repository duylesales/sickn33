---
Title: "SBOM for Startups: Building a Software Bill of Materials Before Customers and Regulators Ask"
Keywords: sbom for startups, software bill of materials, cyclonedx vs spdx, sbom cyber resilience act, generate sbom npm project, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# SBOM for Startups: Building a Software Bill of Materials Before Customers and Regulators Ask

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SBOM for Startups: Building a Software Bill of Materials Before Customers and Regulators Ask",
  "description": "A practical guide to SBOMs for startups with AI-built products: what a software bill of materials contains, the NTIA minimum elements, CycloneDX versus SPDX, how the EU Cyber Resilience Act timeline affects software products, generating SBOMs automatically in CI and using them for vulnerability and licence management.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-09",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/sbom-for-startups" },
  "citation": [
    { "@type": "CreativeWork", "name": "NTIA: The Minimum Elements for a Software Bill of Materials", "url": "https://www.ntia.gov/report/2021/minimum-elements-software-bill-materials-sbom" },
    { "@type": "CreativeWork", "name": "CycloneDX", "url": "https://cyclonedx.org/" },
    { "@type": "CreativeWork", "name": "SPDX", "url": "https://spdx.dev/" },
    { "@type": "CreativeWork", "name": "European Commission: Cyber Resilience Act", "url": "https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act" },
    { "@type": "CreativeWork", "name": "Anchore Syft on GitHub", "url": "https://github.com/anchore/syft" }
  ]
}
</script>

An SBOM for startups used to be something only defence contractors and medical device makers worried about. That is changing quickly. Enterprise customers now ask for a software bill of materials in security questionnaires, public sector tenders mention it, and the EU Cyber Resilience Act makes SBOMs part of the technical documentation for many products with digital elements. If your product was built with Lovable, Bolt, v0 or Cursor, it probably contains hundreds of open-source packages you have never looked at. An SBOM is simply the list of them, in a standard format that tools can read.

This guide explains what an SBOM is, which formats exist, when you actually need one, how to generate it automatically and, most importantly, how to use it so it is more than a file you send once and forget.

## Key Takeaways

- **An SBOM is an ingredients list for software:** every component, its version, supplier and how components depend on each other.
- **The NTIA minimum elements** from 2021 define the baseline fields that most SBOM requests expect.
- **CycloneDX and SPDX are the two main formats.** Both are open standards; pick the one your customers or tools prefer.
- **The Cyber Resilience Act** entered into force on 10 December 2024, with reporting obligations from 11 September 2026 and main obligations from 11 December 2027. Pure SaaS is largely outside its scope, but installed software, apps and devices often are not.
- **Generate SBOMs automatically in CI** for every release, not by hand.
- **Use the SBOM:** match it against vulnerability databases and licence policies continuously.

## What an SBOM Is

A software bill of materials lists the components that make up a piece of software. For a typical AI-built web app, those components are mostly open-source packages from npm, plus the runtime, a base container image if you use one, and any vendored libraries. Because packages depend on other packages, the full list is usually far longer than your `package.json` suggests. A Lovable or Vite project with twenty direct dependencies can easily include several hundred indirect ones.

The value of an SBOM is speed. When a serious vulnerability is announced in a widely used library, the first question is "are we affected?". With an up-to-date SBOM, you can answer in minutes by searching a file. Without one, you are digging through lockfiles, deployment images and old branches while customers wait.

## The NTIA Minimum Elements

In July 2021, the US National Telecommunications and Information Administration published "The Minimum Elements for a Software Bill of Materials", following a US executive order on improving cybersecurity. Although it is a US document, its definitions are widely used in Europe as well. The minimum data fields per component are:

| Field | Meaning |
| --- | --- |
| Supplier name | Who created or maintains the component |
| Component name | The name of the package or library |
| Version | The exact version included |
| Other unique identifiers | Such as package URLs or CPE identifiers that tools use for matching |
| Dependency relationship | Which component includes which |
| Author of SBOM data | Who generated the SBOM |
| Timestamp | When it was generated |

The report also describes practices such as generating SBOMs automatically, using machine-readable formats and updating the SBOM whenever the software changes.

## CycloneDX or SPDX?

Two open formats dominate:

- **CycloneDX**, an OWASP project, was designed with security use cases in mind. It supports components, dependencies, vulnerabilities and related information in JSON or XML.
- **SPDX**, maintained under the Linux Foundation and also published as an ISO standard, started with a strong focus on licence information and is widely used in open-source compliance.

Both satisfy the minimum elements, and most tools can produce either. A practical rule for founders: if a customer or tender specifies a format, use that one. Otherwise, CycloneDX JSON is a good default for security-oriented requests, and many tools can convert between the two when needed.

## Do You Need an SBOM?

There are three common triggers.

**Customer requests.** Larger B2B customers, especially in finance, healthcare and the public sector, include SBOM questions in vendor assessments. Being able to deliver one quickly is a signal of maturity, and an SBOM can replace pages of questionnaire answers about open-source management.

**The Cyber Resilience Act.** The European Commission's page on the CRA states that it entered into force on 10 December 2024, that reporting obligations for actively exploited vulnerabilities apply from 11 September 2026 and that the main obligations apply from 11 December 2027. The CRA covers products with digital elements placed on the EU market, such as installable software, mobile apps and connected devices. It requires manufacturers to identify and document components, including by drawing up an SBOM as part of the technical documentation. Pure software-as-a-service is generally treated as a service and falls outside the CRA's main scope, but many founders also ship a desktop app, a mobile app, a browser extension or an on-premise version, which may be in scope. If you are unsure, check the Commission's guidance and get advice for your specific product.

**Your own security process.** Even without external pressure, an SBOM is the foundation for knowing what you run and reacting quickly to vulnerabilities.

## What to Include for an AI-Built Web App

Decide the scope of each SBOM deliberately:

- **Frontend bundle:** the npm packages that end up in the JavaScript your users download.
- **Backend:** Edge Functions, API servers and their dependencies.
- **Container images:** if you deploy containers, the operating system packages in the base image matter as much as your npm packages.
- **Mobile or desktop apps:** native dependencies and frameworks such as Capacitor or Electron.

Managed services, such as your database provider or payment provider, are not usually listed as components in an SBOM, but they belong in your sub-processor list and vendor inventory. Keep the distinction clear: an SBOM describes the software you ship or run, not every company you work with.

## Step 1: Make Builds Reproducible

An SBOM is only as accurate as your build. AI-generated projects sometimes lack a lockfile, mix package managers or install packages at deploy time with floating versions. Fix that first:

- Commit a lockfile such as `package-lock.json`, `pnpm-lock.yaml` or `bun.lockb`, and use one package manager consistently.
- Pin base images to specific versions or digests if you use containers.
- Build in CI from a clean environment, not on a laptop.

## Step 2: Generate SBOMs Automatically

Several free tools generate SBOMs from a project or image. Syft, maintained by Anchore, can scan source directories and container images and output CycloneDX or SPDX. Recent versions of npm include an `npm sbom` command for Node projects. CycloneDX also provides generators for many ecosystems.

Add a step to your CI pipeline that generates an SBOM for every release and stores it as a build artefact, named with the version and date. For container-based deployments, generate it from the final image, because that reflects exactly what runs.

## Step 3: Use It for Vulnerability Management

An SBOM sitting in a folder helps nobody. Connect it to vulnerability data:

- Scan SBOMs against vulnerability databases with tools such as Grype, OSV-Scanner or a commercial platform.
- Run scans not only at build time but regularly, because new vulnerabilities are published for old versions every day.
- Define what triggers action: for example, critical vulnerabilities in components that are actually reachable in production are fixed within days, low-risk findings in development tools are handled in normal updates.

Combine this with automated dependency updates, such as Dependabot or Renovate, so fixing usually means merging a pull request rather than starting a project.

## Step 4: Use It for Licence Compliance

The same component list tells you which open-source licences you depend on. Most npm packages use permissive licences such as MIT or Apache 2.0, but some use copyleft licences with conditions that matter if you distribute software, for example in a desktop app or an on-premise version. Run a licence check against your SBOM and agree with your advisers which licences need review. AI tools add dependencies freely, so this is worth automating.

## Step 5: Share It the Right Way

When a customer asks for an SBOM, send the one matching the version they use, in the format they request, with a short note on scope: which parts of the product it covers and when it was generated. Some companies publish SBOMs on request only, others provide them in a customer portal. Avoid sending SBOMs to anyone who asks without a business reason; they reveal your technology stack in detail.

For the CRA, keep SBOMs as part of your technical documentation for the period the regulation requires, and make sure you can produce the SBOM for any version still supported.

## Why AI Coding Tools Make SBOMs More Important

AI builders add dependencies with remarkable ease. Ask for a date picker, a chart, a PDF export or a drag-and-drop list, and a new package appears, often with its own tree of dependencies. Nobody reviews whether the package is maintained, whether a smaller alternative already exists in the project or whether two packages now do the same job. Over months, the dependency list grows faster than anyone realises.

There is also a newer risk: models sometimes suggest package names that do not exist, or that closely resemble popular ones. Attackers have started registering such names on public registries in the hope that generated code installs them. An SBOM generated on every release makes these additions visible. Review the diff between the previous and current SBOM as part of each release, just as you review code: new components should be expected and explainable. A sudden unfamiliar package, especially one with very few downloads or a name similar to a well-known library, deserves a closer look before it reaches production.

## A Realistic Path for a Small Team

| Stage | What to do |
| --- | --- |
| This month | Lockfile, clean CI build, one SBOM per release stored as an artefact |
| Next month | Automated vulnerability scan of the SBOM, weekly and on every release |
| Next quarter | Licence policy check, a short process for customer SBOM requests |
| Before shipping installable software in the EU | Map CRA obligations, vulnerability handling and reporting process, documentation retention |

## Common Mistakes With SBOMs

- Generating an SBOM once for a questionnaire and never again.
- SBOMs from a developer laptop that do not match production.
- Listing only direct dependencies and missing the transitive ones.
- Ignoring container base images.
- Collecting vulnerability reports without a rule for what gets fixed when.
- Treating pure SaaS and installable products the same under the CRA without checking scope.

## How LaunchStudio Helps

In a Launch & Grow project, we make your builds reproducible, add SBOM generation and vulnerability scanning to CI, set up automated dependency updates and licence checks and prepare a simple process for answering customer requests. If you ship installable software in the EU, we help you map what the CRA timeline means for your product with your legal advisers.

LaunchStudio is powered by Manifera, a software development company with more than 11 years of experience, whose engineers have delivered 160+ projects. Meet the team at Herengracht 420 in Amsterdam, with development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Six Hundred Packages Nobody Had Counted

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Enschede sells a field inspection app for installers, built with Lovable for the web and wrapped with Capacitor for Android and iOS. A large installation company asks for an SBOM and a description of vulnerability handling as part of its supplier assessment.

The review finds no lockfile in one part of the project, two package managers in use, builds run from the founder's laptop and no idea of how many components the app contains. Once builds run in CI, the first generated SBOM lists over six hundred components, including several with known vulnerabilities in outdated versions.

The fix standardises on one package manager with a lockfile, moves builds to CI, generates CycloneDX SBOMs for web and mobile releases, adds weekly vulnerability scans with clear fix timelines, enables automated dependency updates and documents the process in two pages for the customer.

**Result:** the founder delivers the SBOM and process description within the customer's deadline, and future requests take minutes.

**Cost & Timeline:** within the Launch & Grow range (from €2,500 to €7,500, fixed price, plus €49 per month for ongoing support), typically about two weeks.

## Frequently Asked Questions

### (Scenario: a customer security questionnaire) What is an SBOM?

A software bill of materials is a machine-readable list of the components in your software, with versions, suppliers and dependency relationships. It lets you and your customers check quickly whether you are affected by a vulnerability.

### (Scenario: choosing a format) Should I use CycloneDX or SPDX?

Use the format your customer or tender asks for. Both are open standards that cover the NTIA minimum elements. CycloneDX is a common default for security use, and many tools can output either format.

### (Scenario: an EU software company) Does the Cyber Resilience Act require an SBOM?

For products with digital elements in scope, the CRA requires manufacturers to document components, including an SBOM, as part of technical documentation. Main obligations apply from 11 December 2027. Pure SaaS is largely outside its main scope, but apps and installable software often are not.

### (Scenario: preparing for larger customers) How does Manifera manage software components for clients?

Manifera's engineers build in CI with lockfiles, generate SBOMs for each release, scan them against vulnerability databases and automate dependency updates and licence checks. LaunchStudio applies the same approach to AI-built products.

### (Scenario: a small team with little time) How often should I generate an SBOM?

Automatically for every release, and scan it against vulnerability data regularly, at least weekly. A one-time SBOM becomes outdated with the next deployment.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is an SBOM?",
      "acceptedAnswer": { "@type": "Answer", "text": "A machine-readable list of software components with versions, suppliers and dependencies." }
    },
    {
      "@type": "Question",
      "name": "Should I use CycloneDX or SPDX?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use what your customer asks for; both are open standards covering the minimum elements." }
    },
    {
      "@type": "Question",
      "name": "Does the Cyber Resilience Act require an SBOM?",
      "acceptedAnswer": { "@type": "Answer", "text": "For in-scope products, yes, as part of technical documentation, with main obligations from 11 December 2027." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera manage software components for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "CI builds, per-release SBOMs, vulnerability scans and automated updates and licence checks." }
    },
    {
      "@type": "Question",
      "name": "How often should I generate an SBOM?",
      "acceptedAnswer": { "@type": "Answer", "text": "For every release, with regular vulnerability scans at least weekly." }
    }
  ]
}
</script>
