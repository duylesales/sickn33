---
title: "Terraform Infrastructure as Code: Cloud Environments Clients Can Own"
keywords: "terraform infrastructure as code, infrastructure as code services, terraform vs opentofu, terraform modules, cloud infrastructure ownership"
buyer_stage: "Consideration"
target_persona: "CTO / Head of IT Infrastructure"
---

# Terraform Infrastructure as Code: Cloud Environments Clients Can Own

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Terraform Infrastructure as Code: Cloud Environments Clients Can Own",
  "description": "How to use Terraform infrastructure as code so that cloud environments built by a software partner remain owned and understood by the client: why infrastructure as code matters, Terraform and the OpenTofu fork after the licence change, repository structure and modules, state management, environments, CI/CD workflows, security scanning, secrets, drift detection, cost control, documentation and handover, and contract clauses for ownership.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-18",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/terraform-infrastructure-as-code"},
  "citation": [
    {"@type": "CreativeWork", "name": "HashiCorp Developer: Terraform documentation", "url": "https://developer.hashicorp.com/terraform/docs"},
    {"@type": "CreativeWork", "name": "HashiCorp: HashiCorp adopts Business Source License", "url": "https://www.hashicorp.com/blog/hashicorp-adopts-business-source-license"},
    {"@type": "CreativeWork", "name": "OpenTofu", "url": "https://opentofu.org/"},
    {"@type": "CreativeWork", "name": "Checkov: policy as code for infrastructure", "url": "https://www.checkov.io/"}
  ]
}
</script>

Many companies discover too late that they do not really own their cloud environment. A software partner set up servers, databases, networks and permissions by clicking through a cloud console. Everything works, but nobody on the client side knows exactly what exists, why it was configured that way or how to rebuild it. When the partner relationship ends, or an auditor asks how production is secured, the answers are hard to find.

Infrastructure as code solves this by describing cloud infrastructure in version-controlled files that can be reviewed, tested and applied automatically. Terraform is the most widely used tool for this across cloud providers. This guide explains how to use Terraform infrastructure as code so that environments are reproducible, secure and genuinely owned by the client.

## Key Takeaways

- **Infrastructure as code makes cloud environments reproducible, reviewable and auditable.**
- **Terraform is the most common multi-cloud tool**; OpenTofu is an open-source fork created after Terraform's licence change in 2023.
- **Store code and state in client-owned accounts and repositories** from day one.
- **Structure code in modules and environments**, with clear naming and documentation.
- **Apply changes through CI/CD pipelines** with plans reviewed before apply.
- **Scan for security issues and detect drift** continuously.
- **Make ownership explicit in contracts**: code, state, accounts and credentials belong to the client.

## Why Infrastructure as Code Matters

Manual infrastructure has predictable problems:

- **No single source of truth**: the actual configuration lives only in the cloud console.
- **Inconsistent environments**: test and production differ in subtle ways, causing bugs that appear only in production.
- **Slow recovery**: rebuilding after a disaster or creating a new region depends on memory and screenshots.
- **Weak audit trail**: it is hard to show who changed what and why.
- **Vendor dependency**: knowledge sits with the people who clicked.

With infrastructure as code, infrastructure is defined in files, changes go through pull requests and history is preserved in version control. Environments can be recreated, compared and audited. Regulations and standards such as NIS2, DORA and ISO 27001 increasingly expect this kind of change control and documentation.

## Terraform and OpenTofu

Terraform, created by HashiCorp, uses a declarative language called HCL to describe resources across providers such as AWS, Microsoft Azure, Google Cloud and many SaaS platforms. In August 2023, HashiCorp moved Terraform from the open-source Mozilla Public License to the Business Source License, which restricts certain competitive uses. In response, the community created OpenTofu, an open-source fork maintained under the Linux Foundation, which remains largely compatible with Terraform configurations. HashiCorp is now part of IBM.

For most companies using Terraform internally to manage their own infrastructure, the licence change has limited practical impact. Organisations that prefer an open-source licence, or that build products around infrastructure automation, may choose OpenTofu. The concepts and practices in this guide apply to both.

## Ownership From Day One

The most important principle is that the client owns everything:

- **Cloud accounts or subscriptions** are created under the client's organisation, with billing in the client's name.
- **Repositories** for infrastructure code live in the client's version control organisation, with the partner given access.
- **State files**, which record the mapping between code and real resources, are stored in the client's storage, such as an encrypted bucket or a managed Terraform backend in the client's account.
- **Credentials** for pipelines are issued by the client's identity system and can be revoked.
- **Domain names and certificates** are registered to the client.

If a partner hosts any of these in its own accounts, migrating later becomes difficult. Agree on this before work starts, and verify it during the first weeks of the engagement.

## Repository Structure and Modules

A clear structure helps everyone understand the code:

- **Modules** encapsulate reusable building blocks, such as a network, a database cluster, a container platform or a monitoring setup. Each module has inputs, outputs and documentation.
- **Environment configurations** compose modules for development, test, acceptance and production, with environment-specific values.
- **Separation by layer or lifecycle**: foundation resources such as networks and identity change rarely, while application resources change more often. Separate them into different configurations and state files to limit the impact of changes.

Use consistent naming conventions and tags for resources, including environment, owner, cost centre and application. Tags make cost allocation and audits far easier.

Public modules from registries can speed up work, but review them like any dependency: check maintenance, licences and what they create, and pin versions.

## State Management

Terraform state contains details about every managed resource, sometimes including sensitive values. Handle it carefully:

- **Use a remote backend** with locking, such as an object storage bucket with a lock mechanism, or a managed backend.
- **Encrypt state at rest** and restrict access to pipelines and a few administrators.
- **Enable versioning** so previous state can be restored if corrupted.
- **Never commit state files** to version control.
- **Split state** by environment and layer, so one mistake cannot affect everything.

## Environments and Promotion

Keep environments as similar as possible, differing only in size and configuration values. A common approach is to apply the same modules with different variables per environment, promoting changes from development to test to production through the pipeline. This reduces surprises in production and makes test environments meaningful.

For short-lived environments, such as preview environments per feature branch, infrastructure as code makes it possible to create and destroy complete stacks automatically, which supports testing without permanent costs.

## CI/CD Workflows for Infrastructure

Changes to infrastructure should follow the same discipline as application code:

1. **A developer opens a pull request** with infrastructure changes.
2. **The pipeline runs formatting, validation and security scans.**
3. **The pipeline produces a plan** showing exactly which resources will be created, changed or destroyed.
4. **A reviewer approves** after checking the plan, paying particular attention to destroy actions.
5. **After merge, the pipeline applies** the change to the target environment, with additional approval for production.

Restrict direct console changes in production to emergencies, and record them so they can be codified afterwards.

## Security Scanning and Policy as Code

Infrastructure misconfigurations, such as public storage buckets, open security groups, unencrypted databases or overly broad permissions, are a common cause of breaches. Add automated checks:

- **Static scanning** of Terraform code with tools such as Checkov, Trivy or similar scanners.
- **Policy as code** to enforce rules, such as "all storage must be encrypted" or "no public IPs on databases".
- **Least-privilege IAM**: pipelines and applications get only the permissions they need.
- **Peer review** of plans for sensitive resources.

These checks provide evidence for audits and reduce risk from both mistakes and AI-assisted code generation.

## Secrets Management

Never store passwords, API keys or certificates in Terraform code. Use the cloud provider's secrets manager or a dedicated vault, and reference secrets at runtime. Be aware that some resources write sensitive values into state, which is another reason to protect state carefully. Rotate credentials regularly and after team changes.

## Drift Detection

Drift occurs when real infrastructure differs from the code, for example after a manual change in the console or an automatic change by the cloud provider. Schedule regular plans that compare code with reality and alert on differences. Investigate each drift: either codify the change or revert it. Without drift detection, the code gradually loses its value as the source of truth.

## Cost Control

Infrastructure as code helps control costs:

- **Tags** allow costs to be attributed to applications, teams and environments.
- **Cost estimation tools** can show the expected cost impact of a change during review.
- **Scheduled scaling** turns off or reduces non-production environments outside working hours.
- **Right-sizing** becomes a simple code change after monitoring shows over-provisioning.
- **Destroying unused environments** is easy and safe when they are defined in code.

## Data Residency and Compliance

For European companies, infrastructure code is also a compliance tool. Region choices, such as EU regions for data storage, encryption settings, logging and access controls are visible and reviewable in code. Auditors can inspect configuration directly instead of relying on screenshots. Policies can prevent resources from being created outside approved regions. This supports GDPR, NIS2 and sector rules such as DORA.

## Documentation and Handover

Code is documentation, but not all of it. Add:

- **A README per repository** explaining structure, environments and how to run plans.
- **Module documentation** with inputs, outputs and examples, generated where possible.
- **Architecture diagrams** of networks, environments and key services.
- **Runbooks** for common operations, such as adding an environment, rotating credentials or restoring state.
- **Decision records** for important choices, such as region selection or database type.

When a partner relationship changes, this documentation allows another team, internal or external, to take over without starting from scratch.

## Testing Infrastructure Code

Infrastructure code benefits from testing like application code, though the techniques differ. At the simplest level, formatting and validation commands catch syntax errors and invalid references. Static analysis and policy checks catch insecure or non-compliant settings before anything is created. Terraform's built-in test framework and tools such as Terratest allow modules to be deployed into a temporary environment, checked and destroyed automatically, which is valuable for widely reused modules such as networks or database clusters. For most organisations, a pragmatic combination works best: validation and scanning on every change, plan review by a second engineer and automated tests for core modules. Test environments that are created from the same code as production are themselves a form of testing, because problems appear there first.

## Upgrades of Providers and Tool Versions

Terraform providers, the plugins that talk to each cloud's API, release new versions frequently, adding features and occasionally changing behaviour. Pin provider and tool versions in code and in lock files so every run uses the same versions, and upgrade deliberately: read changelogs, run plans in non-production environments and review differences carefully. Schedule upgrades regularly, for example quarterly, rather than letting versions drift for years; large jumps across many versions are harder and riskier than small, frequent steps. The same applies to the Terraform or OpenTofu binary itself and to public modules.

## Multi-Cloud and Hybrid Scenarios

One advantage of Terraform is that a single tool and workflow can manage resources across several providers: a primary cloud, a DNS provider, a content delivery network, monitoring services and SaaS tools such as identity platforms. This does not mean every company should be multi-cloud; most mid-sized organisations are better served by one primary cloud. But managing all infrastructure-like configuration in one place, with one review process, reduces the number of hidden settings that only one person knows about.

## Getting Started in Practice

If you are starting from scratch, begin with a small but complete slice: a network, one application environment and its database, with remote state, a pipeline and scanning in place. Use it to agree on conventions with your partner and team before expanding to more services. Early agreement on structure and naming saves major refactoring later.

## Contract Clauses for Ownership

Include in contracts with infrastructure or software partners:

- All infrastructure code, state, accounts and credentials are the client's property.
- Infrastructure is managed through code in client repositories; manual changes are documented and codified.
- The partner delivers documentation and runbooks as part of the work.
- On termination, the partner hands over access, removes its own credentials and supports a transition period.

## Common Mistakes

- Creating cloud accounts and state storage in the partner's name.
- Mixing manual console changes with Terraform, causing drift.
- One giant state file for all environments.
- Storing secrets in code or unprotected state.
- Using unreviewed public modules without pinned versions.
- Skipping documentation because "the code explains itself".

## How Manifera Builds Client-Owned Infrastructure With Terraform

Manifera designs and manages cloud infrastructure with Terraform and OpenTofu for European clients, always in client-owned accounts and repositories. Since 2014 we have delivered more than 160 projects for over 120 clients, including migrations to EU cloud regions. We structure modules and environments, set up pipelines with plan reviews and security scanning, implement drift detection and cost tagging and deliver documentation and runbooks so your team stays in control. Our work is coordinated from Herengracht 420 in Amsterdam and delivered from our development centre in Ho Chi Minh City. See our [migration to NL and EU cloud services](https://www.manifera.com/services/migration-to-nl-euro-cloud-en/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO inheriting a manual cloud setup) Can we move existing infrastructure into Terraform?

Yes. Existing resources can be imported into Terraform state and described in code, step by step. Start with critical production resources and use drift detection to confirm the code matches reality.

### (Scenario: Procurement manager reviewing a contract) How do we make sure we own our cloud environment?

Require that accounts, repositories, state and credentials are in your organisation's name and that all changes go through code. Include handover obligations in the contract.

### (Scenario: IT manager choosing tools) Should we use Terraform or OpenTofu?

For internal infrastructure management, both work and are largely compatible. Choose OpenTofu if an open-source licence is important to you; choose Terraform if you use HashiCorp's commercial products.

### (Scenario: Security officer preparing an audit) How does infrastructure as code help compliance?

It provides reviewable configuration, change history, automated security checks and evidence of region and encryption settings, which supports NIS2, DORA, ISO 27001 and GDPR.

### (Scenario: Marketing lead thinking about AI visibility) Does infrastructure affect our search and AI visibility?

Reliable, fast hosting affects user experience and crawling. CEO Herre Roelevink sees stable infrastructure as a foundation for visibility, because search engines and AI answer engines favour sites that are consistently available and fast.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO inheriting a manual cloud setup) Can we move existing infrastructure into Terraform?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, by importing resources step by step and checking drift."}},
    {"@type": "Question", "name": "(Scenario: Procurement manager reviewing a contract) How do we make sure we own our cloud environment?", "acceptedAnswer": {"@type": "Answer", "text": "Keep accounts, repositories, state and credentials in your name and require handover."}},
    {"@type": "Question", "name": "(Scenario: IT manager choosing tools) Should we use Terraform or OpenTofu?", "acceptedAnswer": {"@type": "Answer", "text": "Both work; OpenTofu if an open-source licence matters."}},
    {"@type": "Question", "name": "(Scenario: Security officer preparing an audit) How does infrastructure as code help compliance?", "acceptedAnswer": {"@type": "Answer", "text": "It provides reviewable configuration, history and automated checks."}},
    {"@type": "Question", "name": "(Scenario: Marketing lead thinking about AI visibility) Does infrastructure affect our search and AI visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, reliable and fast hosting supports crawling and user experience."}}
  ]
}
</script>
