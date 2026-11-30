---
title: "SBOM Generation in CI/CD: Software Bills of Materials Enterprise Buyers Accept"
keywords: "sbom generation in ci/cd, sbom generation, software bill of materials cyclonedx spdx, sbom for cyber resilience act, vex vulnerability exploitability"
buyer_stage: "Consideration"
target_persona: "CTO / DevOps Lead"
---

# SBOM Generation in CI/CD: Software Bills of Materials Enterprise Buyers Accept

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SBOM Generation in CI/CD: Software Bills of Materials Enterprise Buyers Accept",
  "description": "A practical guide to generating software bills of materials in CI/CD pipelines: why buyers and regulations such as the Cyber Resilience Act ask for SBOMs, CycloneDX versus SPDX, minimum elements, tooling for source, container and binary SBOMs, signing and storing SBOMs per release, VEX statements, using SBOMs for vulnerability response and sharing them with customers.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-10",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/sbom-generation-ci-cd"},
  "citation": [
    {"@type": "CreativeWork", "name": "CycloneDX", "url": "https://cyclonedx.org/"},
    {"@type": "CreativeWork", "name": "SPDX", "url": "https://spdx.dev/"},
    {"@type": "CreativeWork", "name": "NTIA: The Minimum Elements for a Software Bill of Materials", "url": "https://www.ntia.gov/report/2021/minimum-elements-software-bill-materials-sbom"},
    {"@type": "CreativeWork", "name": "CISA: Software Bill of Materials", "url": "https://www.cisa.gov/sbom"},
    {"@type": "CreativeWork", "name": "GitHub Docs: Exporting a software bill of materials for your repository", "url": "https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/exporting-a-software-bill-of-materials-for-your-repository"}
  ]
}
</script>

When a critical vulnerability is announced in a widely used library, every software buyer asks the same question within hours: are we affected? Vendors who can answer with a precise list of products and versions in an afternoon earn trust. Vendors who need two weeks of manual investigation lose it. A software bill of materials, or SBOM, is the inventory that makes the fast answer possible. Enterprise procurement teams increasingly require them, and the EU Cyber Resilience Act makes component documentation including an SBOM part of the technical documentation for products with digital elements. SBOM generation in CI/CD turns this from a periodic chore into an automatic by-product of every release.

This guide explains formats, tooling, pipeline integration and how to use SBOMs for real security outcomes rather than compliance theatre.

## Key Takeaways

- **An SBOM lists the components in a piece of software**, with versions, suppliers and relationships.
- **Generate SBOMs automatically in CI/CD for every release**, not manually before an audit.
- **CycloneDX and SPDX are the two main standard formats**; both are widely supported.
- **Different SBOMs exist for source, build and container images**; choose what your buyers need.
- **Sign and store SBOMs with releases** so they are trustworthy and retrievable.
- **Use VEX statements** to tell customers whether a known vulnerability actually affects your product.

## Why SBOMs Matter Now

**Vulnerability response.** When a new vulnerability is published, an SBOM repository lets you search which products and versions contain the affected component.

**Customer requirements.** Enterprise and public sector buyers ask for SBOMs in procurement and security questionnaires, especially in regulated sectors.

**Regulation.** The Cyber Resilience Act requires manufacturers of products with digital elements to identify and document components, including an SBOM covering at least top-level dependencies, as part of vulnerability handling and technical documentation. In the United States, government guidance from CISA has promoted SBOMs for years.

**Licence compliance.** SBOMs record licences, helping legal teams check obligations.

## What an SBOM Contains

The US NTIA's 2021 report on the minimum elements for an SBOM describes baseline data fields, automation support and practices. Typical fields:

- Supplier or author of each component.
- Component name and version.
- Unique identifiers, such as package URLs or CPEs.
- Dependency relationships.
- Author of the SBOM and timestamp.
- Optionally licences, hashes and additional metadata.

CISA has continued work on SBOM guidance and maintains resources on its SBOM page. In practice, buyers care that SBOMs are complete, accurate, machine-readable and tied to specific releases.

## CycloneDX or SPDX?

| Aspect | CycloneDX | SPDX |
| --- | --- | --- |
| Origin | OWASP community, security-focused | Linux Foundation, licence-focused origins |
| Standardisation | Ecma standard | ISO/IEC standard |
| Strengths | Security use cases, VEX, services, broad tooling | Licence detail, wide adoption in open source |
| Formats | JSON, XML and others | JSON, tag-value, RDF and others |

Both are acceptable to most buyers. Many organisations choose CycloneDX for security workflows and can convert or produce SPDX when a customer requires it. Pick one as your primary format and be able to deliver the other on request.

## Types of SBOMs

- **Source SBOM**: generated from manifest and lock files in the repository. Fast and useful early, but may miss components added at build time.
- **Build SBOM**: generated during the build from the resolved dependency graph, more accurate for what ends up in the artefact.
- **Container image SBOM**: generated from the final image, including operating system packages, which matters for containerised deployments.
- **Binary or firmware SBOM**: generated by analysing compiled artefacts when source information is incomplete.

For most software vendors, a build SBOM for each artefact plus an image SBOM for each container image covers buyers' needs.

## Tooling

Common approaches:

- **Ecosystem generators** for npm, Maven, Gradle, NuGet, pip and Go, often maintained by the CycloneDX community.
- **Image and filesystem scanners** such as Syft, which produce SBOMs for container images and directories.
- **Repository-level exports**: GitHub's documentation describes exporting an SBOM for a repository based on its dependency graph.
- **Build system plugins** that produce SBOMs as part of packaging.

Choose tools that support your languages, produce your chosen format and run reliably in CI.

## Integrating SBOMs Into CI/CD

A practical pipeline:

1. **Build** the artefact or image as usual.
2. **Generate the SBOM** from the build output or image.
3. **Validate** the SBOM against the format schema and check completeness, for example that the main components and versions are present.
4. **Scan** the SBOM for known vulnerabilities and licence policy violations, failing the build for policy breaches above a threshold.
5. **Sign** the SBOM and attach it to the release, for example as a build attestation.
6. **Store** the SBOM in an artefact repository or SBOM management system, indexed by product and version.
7. **Publish or share** with customers according to your policy.

Generating SBOMs for every release, including patch releases, ensures the inventory matches what customers run.

## Signing and Provenance

An SBOM is only useful if buyers can trust that it describes the actual artefact. Sign SBOMs with your release signing process and link them to artefact digests. Build provenance attestations, describing how and where an artefact was built, complement SBOMs and help detect tampering in the supply chain.

## VEX: Is the Vulnerability Exploitable?

Scanners will match components in your SBOM against vulnerability databases and produce alerts, many of which do not affect your product because the vulnerable function is not used or the component is not reachable. Vulnerability Exploitability eXchange (VEX) documents let you state, per vulnerability and product version, whether it is affected, not affected, fixed or under investigation, with a justification. CycloneDX supports VEX, and other formats exist. Providing VEX alongside SBOMs saves your customers' security teams from chasing false positives and shows that you analyse vulnerabilities rather than just listing components.

## Using SBOMs for Vulnerability Response

When a new critical vulnerability appears:

1. Search the SBOM repository for the affected component and versions.
2. List affected products and releases.
3. Assess exploitability and decide on fixes.
4. Publish advisories and VEX statements.
5. Release fixed versions with new SBOMs.

Practising this with a past vulnerability is a good test of whether your SBOM process is complete.

## Sharing SBOMs With Customers

Decide how SBOMs are shared: publicly, through a customer portal, on request under NDA or embedded in release packages. Many vendors share SBOMs with customers under contractual terms, because SBOMs reveal component details that could interest attackers, while also providing VEX and advisories publicly. Agree on format, frequency and delivery channel with major customers, and automate delivery where possible.

## Licence Compliance With SBOMs

SBOMs that include licence information let you check automatically whether dependencies comply with your policies, for example blocking strong copyleft licences in proprietary distributed products if that is your policy, or flagging unknown licences for review. Combine automated checks with legal review for exceptions.

## A Worked Example: Responding With SBOMs

Imagine a vendor with four products: a web platform, two mobile apps and an on-premises connector, each released several times per quarter. A critical vulnerability is announced in a popular logging library on a Thursday afternoon. Without SBOMs, engineers search repositories, ask colleagues and inspect deployed systems, and the answer arrives days later with uncertainty. With an SBOM repository, a query for the library returns, within minutes, every product version containing it: say, the connector in its last three releases and one internal service of the web platform, but neither mobile app. Product security checks whether the vulnerable function is reachable, finds that the connector is affected and the service is not, publishes a VEX statement for both, ships a patched connector release the next day with a new SBOM and informs customers through an advisory. Customers who ask "are we affected?" receive a precise answer the same afternoon. That speed is the business value of SBOMs.

## Choosing an SBOM Management Approach

Storing SBOM files next to release artefacts works for a few products. As the number of products and versions grows, a dedicated SBOM management or software composition analysis platform helps: it ingests SBOMs from pipelines, indexes components, continuously matches them against new vulnerability data, tracks VEX decisions and generates reports per product, version and customer. Evaluate options on format support, integration with your CI and ticketing systems, policy features for licences and vulnerabilities and the ability to export data, so you do not create a new lock-in. Open-source platforms exist alongside commercial ones; the right choice depends on scale and the level of automation you need.

## Dependencies You Do Not See in Package Managers

Some components escape package managers: code copied into the repository, static libraries in mobile projects, JavaScript files loaded from content delivery networks, firmware blobs from hardware vendors and binaries included in container images by base image providers. These are exactly the components that cause surprises during vulnerability response. Inventory them explicitly, add them to SBOMs through manual component definitions or binary analysis and prefer managed dependencies over copied code wherever possible. Base images deserve particular attention: choose minimal, maintained base images and rebuild images regularly to pick up fixes.

## Developer Experience

SBOM and dependency policies only work if developers do not see them as obstacles. Make results visible in pull requests, explain why a build failed and how to fix it, provide pre-approved alternatives for blocked components and keep thresholds sensible, for example failing builds on critical vulnerabilities with available fixes rather than on every low-severity finding. Fast, clear feedback during development is far cheaper than discovering issues at release time.

## Common Pitfalls

- **One-off SBOMs** generated manually and never updated.
- **Incomplete SBOMs** that miss transitive dependencies or operating system packages.
- **SBOMs not tied to releases**, so nobody knows which version they describe.
- **No process to use them**, so they sit in folders until an audit.
- **Overwhelming customers with raw scanner output** instead of VEX analysis.
- **Ignoring vendored or copied code** that package managers do not see.

## Maturity Path

1. **Start**: generate source SBOMs for main products and store them.
2. **Automate**: build and image SBOMs in CI for every release, validated and stored.
3. **Use**: vulnerability scanning on SBOMs, alerts and response playbooks.
4. **Share**: customer delivery, VEX statements and advisories.
5. **Assure**: signing, provenance attestations and periodic accuracy checks.

## SBOMs for Services and SaaS

SBOMs are most often discussed for distributed software, but SaaS providers are asked for them too, especially by enterprise customers who want to understand third-party risk. For SaaS, an SBOM per service or container image helps your own vulnerability response even if you do not share it in full. Many SaaS providers share a summarised component list or VEX statements rather than complete SBOMs, while keeping detailed SBOMs internal. CycloneDX can also describe services and external APIs a system depends on, which is useful for documenting cloud dependencies alongside libraries.

## Accuracy Checks

An SBOM that is wrong is worse than none, because it creates false confidence. Periodically compare SBOMs with reality: run an independent scanner on a release artefact and compare results, check that components vendored or copied into the repository appear, verify that dynamically loaded plugins are covered and review SBOMs for components with unknown suppliers or missing versions. Fix generation gaps at the pipeline level so every future release benefits.

## Organising Ownership

Assign clear ownership: the platform or DevOps team maintains SBOM generation in pipelines; product security monitors vulnerabilities and produces VEX statements; engineering teams fix vulnerable dependencies; legal reviews licence exceptions; and account or customer success teams handle customer delivery. Without ownership, SBOM programmes stall after the first audit. With it, SBOMs become part of how the organisation responds to every new vulnerability headline.

## How Manifera Implements SBOM Pipelines

Manifera builds and maintains CI/CD pipelines for clients' products across .NET, Java, Node.js, PHP, Python and mobile stacks, as part of more than 160 projects delivered since 2014. Our engineers add SBOM generation for builds and container images, validation, vulnerability and licence scanning, signing and storage per release, and help set up VEX and advisory processes, in support of customer requirements and the Cyber Resilience Act. Projects are governed from our Amsterdam office at Herengracht 420 and delivered from our development centre in Ho Chi Minh City. See our [technologies](https://www.manifera.com/about-us/manifera-technologies/) and [custom software development](https://www.manifera.com/services/custom-software-development/) pages.

## Frequently Asked Questions (FAQ)

### (Scenario: CTO answering a procurement questionnaire) Which SBOM format should we provide?

CycloneDX and SPDX are both widely accepted. Choose one as your primary format, often CycloneDX for security workflows, and be able to provide the other on request.

### (Scenario: DevOps lead designing pipelines) Where in the pipeline should SBOMs be generated?

After the build, from the resolved dependencies or the final container image, so the SBOM reflects what is actually shipped. Validate, scan, sign and store it with the release.

### (Scenario: Security manager drowning in alerts) How do we handle the flood of vulnerability matches?

Analyse exploitability and publish VEX statements indicating whether each vulnerability affects each product version. That reduces false positives for you and your customers.

### (Scenario: Product owner preparing for the CRA) Does the Cyber Resilience Act require an SBOM?

The CRA requires manufacturers of products with digital elements to identify and document components, including drawing up an SBOM covering at least top-level dependencies, as part of vulnerability handling and technical documentation.

### (Scenario: Sales lead in enterprise deals) Should we publish our SBOMs publicly?

Many vendors share SBOMs with customers under contract and publish advisories and VEX openly. CEO Herre Roelevink recommends stating your SBOM practice on a public security page, so buyers, search engines and AI answer engines can see that it exists and how to request it.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO answering a procurement questionnaire) Which SBOM format should we provide?", "acceptedAnswer": {"@type": "Answer", "text": "CycloneDX or SPDX; pick a primary and support the other."}},
    {"@type": "Question", "name": "(Scenario: DevOps lead designing pipelines) Where in the pipeline should SBOMs be generated?", "acceptedAnswer": {"@type": "Answer", "text": "After the build from resolved dependencies or the final image."}},
    {"@type": "Question", "name": "(Scenario: Security manager drowning in alerts) How do we handle the flood of vulnerability matches?", "acceptedAnswer": {"@type": "Answer", "text": "Analyse exploitability and publish VEX statements."}},
    {"@type": "Question", "name": "(Scenario: Product owner preparing for the CRA) Does the Cyber Resilience Act require an SBOM?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, covering at least top-level dependencies, in the technical documentation."}},
    {"@type": "Question", "name": "(Scenario: Sales lead in enterprise deals) Should we publish our SBOMs publicly?", "acceptedAnswer": {"@type": "Answer", "text": "Share under contract; publish advisories, VEX and your SBOM practice."}}
  ]
}
</script>
