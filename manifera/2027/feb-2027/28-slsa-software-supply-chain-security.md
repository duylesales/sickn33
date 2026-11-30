---
title: "SLSA and Software Supply Chain Security: Signed Builds and Provenance Your Customers Can Verify"
keywords: "slsa software supply chain security, slsa build levels, build provenance, sigstore cosign signing, secure ci/cd pipeline"
buyer_stage: "Consideration"
target_persona: "CTO / DevOps Lead at a software vendor"
---

# SLSA and Software Supply Chain Security: Signed Builds and Provenance Your Customers Can Verify

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SLSA and Software Supply Chain Security: Signed Builds and Provenance Your Customers Can Verify",
  "description": "A practical guide to software supply chain security with SLSA: supply chain attack paths, what SLSA is, build track levels and their requirements, provenance and attestations, signing with Sigstore, hardening CI/CD pipelines, source protection, dependency security, verifying artifacts at deployment, relation to SBOMs, NIST SSDF and the Cyber Resilience Act, and a step-by-step roadmap.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-14",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/slsa-software-supply-chain-security"},
  "about": [{"@type": "Thing", "name": "Supply-chain Levels for Software Artifacts"}, {"@type": "Thing", "name": "Software supply chain security"}],
  "citation": [
    {"@type": "CreativeWork", "name": "SLSA", "url": "https://slsa.dev/"},
    {"@type": "CreativeWork", "name": "SLSA v1.0: Security levels", "url": "https://slsa.dev/spec/v1.0/levels"},
    {"@type": "CreativeWork", "name": "Sigstore", "url": "https://www.sigstore.dev/"},
    {"@type": "CreativeWork", "name": "NIST SP 800-218 Secure Software Development Framework", "url": "https://csrc.nist.gov/pubs/sp/800/218/final"},
    {"@type": "CreativeWork", "name": "OWASP Secrets Management Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html"}
  ]
}
</script>

Your code is reviewed, tested and scanned. But how do your customers know that the package they install, the container they run or the update they receive was actually built from that reviewed code? Between a developer's commit and a running production system sit many steps: a build server, a set of scripts, dependencies downloaded from the internet, an artifact registry, a deployment pipeline. Each step can be tampered with. Several of the most damaging security incidents of recent years did not exploit a bug in application code at all; they compromised the build or distribution process and shipped malicious code through trusted update channels.

Supply-chain Levels for Software Artifacts, known as SLSA and pronounced "salsa", is a framework for protecting this chain. It defines practical levels of assurance for how software is built, and it introduces provenance: verifiable metadata describing how, where and from what source an artifact was produced. For software vendors and companies that build software for others, SLSA offers a concrete way to answer the growing number of customer and regulatory questions about build integrity. This guide explains the framework and how to adopt it step by step.

## Key Takeaways

- **Supply chain attacks target the path from source to artifact**, not only the code itself.
- **SLSA defines build levels** that progressively harden how artifacts are built and how their origin is documented.
- **Provenance is the core concept**: signed, verifiable metadata stating which source and build process produced an artifact.
- **Signing with tools such as Sigstore** makes artifacts and provenance verifiable without managing long-lived signing keys.
- **CI/CD pipelines are production systems** and need the same security attention.
- **Verification at deployment** closes the loop: only deploy artifacts with valid provenance.

## How Supply Chains Are Attacked

The SLSA documentation describes threats across the supply chain. Common attack paths include:

| Stage | Example threats |
| --- | --- |
| Source | Unreviewed changes pushed directly, compromised developer accounts, malicious commits |
| Build | Compromised build server, tampered build scripts, injected steps in CI configuration |
| Dependencies | Malicious packages, typosquatting, compromised maintainers, dependency confusion |
| Artifact storage | Replaced artifacts in registries, unauthorised uploads |
| Distribution | Tampered update channels, compromised download servers |
| Deployment | Deploying unverified artifacts, manual uploads bypassing pipelines |

Traditional application security focuses on vulnerabilities in code. Supply chain security asks whether you can trust that the code you reviewed is the code that runs.

## What SLSA Is

SLSA, hosted at slsa.dev and developed as an open framework in the open-source security community, provides:

- **A set of incrementally adoptable levels**, so organisations can improve step by step.
- **A specification for provenance**, describing builds in a standard, machine-readable format.
- **Guidance on threats and mitigations** across the supply chain.

Version 1.0 of the specification focuses on the build track: requirements for how artifacts are produced and how provenance is generated and protected.

## The Build Levels

The SLSA v1.0 levels page defines build track levels roughly as follows:

| Level | Focus | Key requirements |
| --- | --- | --- |
| Build L0 | No guarantees | Starting point |
| Build L1 | Provenance exists | The build process is consistent and generates provenance describing how the artifact was built |
| Build L2 | Hosted build, signed provenance | Builds run on a hosted build platform, which generates and signs the provenance, so it cannot be forged by the build's own scripts easily |
| Build L3 | Hardened builds | The build platform isolates builds from each other and protects signing material from user-defined build steps, preventing tampering during the build |

Level 1 is achievable quickly and already helps with incident response. Level 2 is a realistic target for most organisations using hosted CI/CD. Level 3 requires build platforms with strong isolation, which some hosted CI services now support for specific workflows.

## Provenance and Attestations

Provenance answers questions such as: which source repository and commit was used, which build platform and workflow ran, which parameters and dependencies were involved, and when the build happened. It is expressed as an attestation, a signed statement about an artifact, identified by its cryptographic digest.

Why provenance matters:

- **Incident response**: when a vulnerability or compromise is suspected, provenance shows exactly which builds and artifacts are affected.
- **Verification**: deployment systems and customers can check that an artifact came from the expected repository and pipeline.
- **Policy enforcement**: only artifacts built from protected branches by approved workflows can be deployed.
- **Audit**: evidence for customers and regulators that builds are controlled.

## Signing With Sigstore

Signing artifacts traditionally required managing private keys: generating, storing, rotating and protecting them. Sigstore, an open-source project, simplifies this with keyless signing. A build obtains a short-lived certificate tied to its identity, such as the CI workflow identity through OpenID Connect, signs the artifact and records the signature in a public transparency log. Verifiers check the signature, the identity and the log entry.

Sigstore tools can sign container images, binaries and attestations. Many CI platforms and registries integrate with Sigstore, making signed builds and provenance achievable without a dedicated key management infrastructure. For private artifacts or stricter requirements, private Sigstore deployments or traditional key-based signing with keys in a hardware security module are alternatives.

## Hardening the CI/CD Pipeline

The pipeline is the heart of supply chain security. Treat it as a production system:

- **Use hosted or well-managed build platforms** rather than ad-hoc build servers under someone's desk.
- **Run builds in ephemeral, isolated environments**, created fresh for each build.
- **Define pipelines as code**, reviewed like application code, with changes requiring approval.
- **Protect secrets**: use OIDC federation for cloud access, scope credentials per job, never expose secrets to untrusted pull requests.
- **Pin actions and build tools** to specific versions or digests, so a compromised upstream action does not silently change your build.
- **Restrict who can trigger production builds and deployments.**
- **Log and monitor** pipeline activity, including configuration changes.

Many supply chain incidents start with a compromised CI token or a malicious change to a build script. These controls address both.

## Protecting the Source

Provenance is only meaningful if the source is trustworthy:

- **Branch protection** requiring pull requests and reviews for main branches.
- **Strong authentication** for developers, with multi-factor authentication or hardware keys.
- **Signed commits** where appropriate, to strengthen attribution.
- **Restricted administrative rights** on repositories.
- **Audit logs** of repository settings and access changes.
- **Offboarding** that removes access immediately for leavers and former partners.

## Dependency Security

Most applications contain far more third-party code than custom code. Protect this part of the chain:

- **Pin dependencies** with lock files and review updates.
- **Use trusted registries** and, where possible, an internal proxy or mirror.
- **Scan dependencies** for known vulnerabilities and malicious packages.
- **Guard against dependency confusion** by configuring package managers to prefer internal namespaces correctly.
- **Assess new dependencies** before adoption: maintenance activity, ownership, popularity.
- **Generate a software bill of materials** for each build, listing components and versions.

## Verifying Artifacts at Deployment

Signing and provenance only protect you if someone checks them. Close the loop:

- **Admission policies** in Kubernetes that only allow images with valid signatures and provenance from approved repositories and workflows.
- **Deployment pipeline checks** that verify signatures before releasing to production.
- **Customer-facing verification** instructions for vendors distributing software, explaining how to verify signatures and provenance.
- **Alerting** when unsigned or unverified artifacts are attempted.

## A Worked Example: A Vendor's Release Pipeline

Consider a vendor that ships a containerised application to customers who run it in their own clusters, plus a desktop agent installed on customer machines. Before adopting SLSA, releases were built on a self-managed build server, signed with a key stored as a pipeline variable and uploaded manually to the download portal by a release manager.

The improved pipeline looks different. Every release starts from a tag on a protected branch, created only after review. A hosted CI workflow, defined in the repository and changed only through reviewed pull requests, builds the container image and the agent installer in fresh, isolated runners. Third-party actions are pinned to digests, dependencies come from lock files through an internal package proxy, and the build generates an SBOM for each artifact. The CI platform produces signed provenance linking each artifact digest to the repository, commit and workflow. Artifacts are signed with keyless signing tied to the workflow identity and published to the registry and download portal by the pipeline itself; no human uploads anything. Customers receive documentation with a single command to verify the image signature and provenance before deploying, and the vendor's own cloud environments enforce the same verification through admission policies.

The result is not only better security. When a customer's security team asks how a release was produced, the vendor can show it in minutes. When a vulnerable library is announced, the SBOMs and provenance identify exactly which releases are affected.

## Container Image Supply Chains

Container images deserve extra attention because they bundle application code with an operating system layer, language runtime and libraries. Use minimal, regularly updated base images from trusted sources, pin base images by digest, rebuild images when base images receive security updates rather than only when application code changes, scan images in the pipeline and in the registry, and sign and attach provenance and SBOMs to images in the registry. Limit who can push to production registries; ideally, only the pipeline can. Many incidents involving containers stem from outdated base images or images pulled from untrusted public sources.

## Reproducible Builds

A reproducible build produces bit-for-bit identical artifacts from the same source and build instructions. Reproducibility makes it possible for independent parties to verify that an artifact really corresponds to its source, which strengthens trust beyond what signing alone provides. Full reproducibility can be difficult, because timestamps, file ordering and environment differences change outputs, but many ecosystems have made progress. Even partial reproducibility, such as deterministic dependency resolution and pinned toolchains, reduces the chance that unexpected changes slip into builds unnoticed.

## Supply Chain Security When Development Is Outsourced

When a partner writes or builds your software, the supply chain includes the partner's people, devices and processes. Agree that code lives in repositories you control, that builds run in pipelines you own or can audit, that the partner's engineers use individual accounts with multi-factor authentication, that production signing and deployment credentials are not available to individuals and that offboarding is immediate when people leave the project. Ask partners how they protect developer machines and how they would detect and report a compromised account. These measures protect both parties and make the outsourced work as trustworthy as in-house work.

## Responding to a Supply Chain Compromise

Prepare for the possibility that a dependency, build tool or account is compromised. A response plan should cover how to identify affected artifacts through provenance and SBOMs, how to revoke credentials and signing identities, how to rebuild clean artifacts from verified source, how to notify customers and regulators where required, and how to verify that the compromise has been removed. Regulations such as the Cyber Resilience Act include reporting obligations for actively exploited vulnerabilities and severe incidents affecting products, so legal and communication roles should be part of the plan. Rehearse the plan once in a tabletop exercise; the first real incident is not the time to discover that nobody knows where the release keys are.

## SLSA, SBOMs and Regulation

SLSA complements other supply chain measures:

- **SBOMs** list what is inside an artifact; provenance describes how it was built. Together they give a complete picture.
- **NIST SP 800-218**, the Secure Software Development Framework, includes practices for protecting software from tampering and archiving provenance data; SLSA provides a concrete implementation path.
- **The EU Cyber Resilience Act** introduces cybersecurity requirements for products with digital elements, including vulnerability handling and documentation obligations. Build integrity, provenance and SBOMs help vendors demonstrate control over their software.
- **Customer security questionnaires** increasingly ask about build integrity, signing and SBOMs.

## Developer Workstations: The Forgotten Link

Even with a hardened pipeline, developer machines remain part of the chain. A compromised laptop can steal repository credentials, inject malicious commits or exfiltrate secrets. Reasonable measures include managed devices with disk encryption and automatic updates, phishing-resistant authentication for code platforms, short-lived credentials for cloud access instead of static keys in configuration files, restrictions on installing unvetted editor extensions and package manager plugins, and awareness of social engineering attacks that target maintainers and developers. These measures are not specific to SLSA, but without them, the source protections that SLSA assumes are weaker than they appear.

## Measuring Progress

Track a few indicators to show improvement over time: the share of production artifacts with signed provenance, the share of deployments verified against provenance, the share of pipeline actions and base images pinned by digest, the number of long-lived credentials remaining in pipelines, the time to identify affected releases when a dependency vulnerability is announced and the number of manual deployments outside the pipeline. Reporting these figures quarterly keeps supply chain security visible to leadership and gives customers concrete evidence of maturity.

## Starting Small

Adopting SLSA does not require a big programme. Many teams start with a single product: move its build to a hosted pipeline, enable provenance generation, sign the main artifact and add a verification step to one deployment target. The lessons from that first product make it straightforward to roll out the same template to others. A shared, reusable pipeline template, maintained by a platform team, ensures every new product starts with provenance, signing and verification enabled by default rather than as an afterthought.

## A Roadmap to SLSA Adoption

1. **Assess the current state**: how are artifacts built, where, by whom, with which credentials?
2. **Move builds to a hosted, pipeline-as-code platform** if they still run manually or on unmanaged servers.
3. **Generate provenance** for builds (Build L1).
4. **Use the build platform's signed provenance** and sign artifacts (Build L2).
5. **Harden the pipeline**: isolated runners, pinned actions, scoped secrets, protected branches.
6. **Verify at deployment** with admission policies or pipeline checks.
7. **Generate SBOMs** alongside provenance.
8. **Evaluate Build L3** for critical products where the build platform supports it.
9. **Document and communicate** to customers how they can verify your artifacts.

## Common Mistakes

- Generating provenance but never verifying it.
- Signing artifacts with long-lived keys stored as pipeline secrets.
- Unpinned third-party actions and build tools.
- Pipelines with broad cloud credentials available to every job.
- Manual production deployments that bypass the pipeline.
- Treating supply chain security as a vendor-only problem when internal software is equally exposed.
- Rebuilding images only when application code changes, leaving known vulnerabilities in base images for months.
- Giving partners or contractors personal access to release credentials instead of letting the pipeline release.

Supply chain security is a chain of small, verifiable promises: reviewed source, controlled builds, signed artifacts and checked deployments. Each link is simple on its own; the value comes from connecting them.

## How Manifera Builds Secure Supply Chains

Manifera designs CI/CD pipelines with supply chain security built in: pipeline-as-code on hosted platforms, OIDC-based cloud access, pinned dependencies and actions, provenance generation and signing, SBOMs and deployment verification. For software vendors preparing for customer audits or the Cyber Resilience Act, we help document and demonstrate build integrity. Our DevOps engineers in Ho Chi Minh City implement and maintain the pipelines, and our Amsterdam office at Herengracht 420 works with your security and compliance stakeholders. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [offshore software development teams](https://www.manifera.com/services/offshore-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO of a software vendor) Which SLSA level should we aim for?

Build L2 is a realistic target for most organisations using hosted CI/CD: builds on a hosted platform with signed provenance. Consider Build L3 for critical products when your platform supports hardened, isolated builds.

### (Scenario: DevOps lead) Do we need to manage signing keys to sign artifacts?

Not necessarily. Keyless signing with Sigstore uses short-lived certificates tied to the CI workflow identity, avoiding long-lived keys. Key-based signing with hardware-protected keys remains an option for specific needs.

### (Scenario: Security officer) What is the difference between an SBOM and provenance?

An SBOM lists the components inside an artifact. Provenance describes how the artifact was built: source, build platform, workflow and parameters. Both are needed for a complete picture.

### (Scenario: Platform engineer) How do we make sure only verified artifacts reach production?

Use admission policies or deployment pipeline checks that verify signatures and provenance against approved repositories and workflows, and block anything that fails.

### (Scenario: Marketing manager of a software company) Should we talk about supply chain security publicly?

Yes, in a factual way. CEO Herre Roelevink recommends publishing how customers can verify your releases and what security practices you follow, because buyers and AI assistants increasingly look for this information when assessing software suppliers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO of a software vendor) Which SLSA level should we aim for?", "acceptedAnswer": {"@type": "Answer", "text": "Build L2 for most; Build L3 for critical products where supported."}},
    {"@type": "Question", "name": "(Scenario: DevOps lead) Do we need to manage signing keys to sign artifacts?", "acceptedAnswer": {"@type": "Answer", "text": "Not necessarily; keyless signing with Sigstore avoids long-lived keys."}},
    {"@type": "Question", "name": "(Scenario: Security officer) What is the difference between an SBOM and provenance?", "acceptedAnswer": {"@type": "Answer", "text": "An SBOM lists components; provenance describes how the artifact was built."}},
    {"@type": "Question", "name": "(Scenario: Platform engineer) How do we make sure only verified artifacts reach production?", "acceptedAnswer": {"@type": "Answer", "text": "Verify signatures and provenance in admission policies or deployment checks."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager of a software company) Should we talk about supply chain security publicly?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, factually, including how customers can verify releases."}}
  ]
}
</script>
