---
title: "Policy as Code: Enforcing Security and Compliance Rules Automatically With Open Policy Agent"
keywords: "policy as code, open policy agent, opa rego, kubernetes admission control, compliance automation"
buyer_stage: "Consideration"
target_persona: "Head of Platform / Security Lead in a Regulated Software Organisation"
---

# Policy as Code: Enforcing Security and Compliance Rules Automatically With Open Policy Agent

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Policy as Code: Enforcing Security and Compliance Rules Automatically With Open Policy Agent",
  "description": "A practical guide to policy as code with Open Policy Agent: why manual policy checks fail, decoupling policy decisions from enforcement, Rego policies, structured decisions, enforcement points in CI/CD, Kubernetes admission control with OPA Gatekeeper, infrastructure as code checks, application authorisation, testing and versioning policies, audit and decision logs, rollout strategy, governance and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-12",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/policy-as-code-opa"},
  "about": [{"@type": "Thing", "name": "Policy as code"}, {"@type": "Thing", "name": "Open Policy Agent"}, {"@type": "Thing", "name": "Compliance automation"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Open Policy Agent documentation", "url": "https://www.openpolicyagent.org/docs/latest/"},
    {"@type": "CreativeWork", "name": "OPA for Kubernetes Admission Control", "url": "https://www.openpolicyagent.org/docs/latest/kubernetes-introduction/"},
    {"@type": "CreativeWork", "name": "CNCF Platforms White Paper", "url": "https://tag-app-delivery.cncf.io/whitepapers/platforms/"}
  ]
}
</script>

A Dutch payments company must comply with strict security requirements from its regulator, auditors and banking partners. Its policies say that containers may only come from the approved registry, every workload must have resource limits, no storage bucket may be public, production databases must be encrypted and only certain roles may approve refunds above a threshold. Today these rules live in documents and are checked manually in reviews and quarterly audits. Violations are found weeks after they happen, and every audit consumes days of engineering time collecting evidence. The head of platform wants rules to be enforced automatically, everywhere, from pipeline to production.

Policy as code means writing such rules in a machine-readable language, storing them in version control and evaluating them automatically wherever decisions are made. Open Policy Agent (OPA) has become a common engine for this. This guide explains the approach, how OPA works and how to introduce policy as code without slowing teams down.

## Key Takeaways

- **Manual policy checks do not scale**: they are slow, inconsistent and find violations after the fact.
- **Policy as code turns rules into versioned, tested, automatically evaluated code**.
- **OPA is a general-purpose policy engine and a graduated CNCF project** that decouples policy decisions from enforcement.
- **Policies are written in Rego**, a declarative language for rules over structured data such as JSON.
- **Enforcement points include CI/CD, Kubernetes admission control, infrastructure as code, API gateways and applications**.
- **OPA Gatekeeper is the recommended way to use OPA for Kubernetes admission control**, according to OPA's documentation, adding a policy library, CRDs and audit.
- **Roll out gradually**: audit mode first, then warnings, then enforcement, with clear messages and exceptions processes.

## Why Policy as Code

Every organisation has rules: security baselines, compliance requirements, architectural standards and business authorisation rules. When those rules live in documents:

- Each reviewer interprets them differently.
- Checks happen late, in reviews or audits, when fixing is expensive.
- Evidence for auditors must be collected manually.
- Rules drift as teams and systems change.

Policy as code addresses these problems. Rules become precise, versioned and testable; they are evaluated automatically at the moment of change; and every decision can be logged as evidence.

## How OPA Works

The OPA documentation describes it as an open source, general-purpose policy engine that unifies policy enforcement across the stack. It provides a high-level declarative language to specify policy as code and simple APIs to offload decision-making from software. OPA is a graduated Cloud Native Computing Foundation project.

The key concept is decoupling: OPA separates policy decision-making from policy enforcement. When software needs a decision, it queries OPA and supplies structured data, such as JSON, as input. OPA evaluates the input against policies and data and returns a decision. The software then enforces it.

According to the documentation, OPA and Rego are domain-agnostic. Examples it lists include which roles a user needs to access a resource, which network ranges egress traffic is allowed to, which registries container images may come from, when a system can be accessed and which system calls a binary in a container may make. Decisions are not limited to allow or deny; policies can return arbitrary structured data, such as a list of violations with explanations.

## Writing Policies in Rego

OPA policies are written in Rego, which the documentation describes as purpose-built for expressing policies over complex hierarchical data structures. The documentation's introductory example uses infrastructure described as JSON: servers, networks and ports, with policies such as "servers reachable from the internet must not expose the insecure http protocol" and "servers may not expose telnet". The policy is evaluated when infrastructure is provisioned and periodically for audits.

Good Rego policies:

- Express one rule per concern, with clear names.
- Return violation messages that explain what is wrong and how to fix it.
- Use data, such as lists of approved registries, separately from logic, so data changes do not require policy changes.
- Are covered by unit tests.

## Enforcement Points

The value of policy as code comes from applying the same rules at multiple points:

| Enforcement point | Example policies | When violations are caught |
|---|---|---|
| Developer workstation and CI | Infrastructure as code and Kubernetes manifests checked against standards | Before merge |
| Kubernetes admission control | Approved registries, resource limits, required labels, no privileged containers | At deployment |
| Infrastructure as code pipelines | No public buckets, encryption required, approved regions | Before provisioning |
| API gateways and service mesh | Which services or users may call which APIs | At request time |
| Applications | Business authorisation, such as refund approval limits | At request time |
| Periodic audits | Existing resources compared with current policies | Continuously |

Catching violations early, in CI, is cheapest. Enforcement at admission or request time is the safety net.

## Kubernetes Admission Control

OPA's documentation explains that Kubernetes admission controllers enforce policies on objects during create, update and delete operations, and that admission control is fundamental to policy enforcement in Kubernetes. Examples it gives of policies with OPA as an admission controller include requiring specific labels on all resources, requiring pods to specify resource requests and limits and preventing conflicting ingress objects. Admission controllers can also mutate objects, for example injecting sidecars, setting annotations or rewriting container images to point at the corporate registry.

OPA Gatekeeper is described by OPA as a specialised project providing first-class integration between OPA and Kubernetes, adding an extensible, parameterised policy library, native Kubernetes custom resources for extending it, called constraint templates, and audit functionality. OPA recommends Gatekeeper for Kubernetes admission control, with plain OPA and kube-mgmt as alternatives when you need OPA's management features such as status logs, decision logs and bundles.

## Infrastructure as Code Checks

Infrastructure defined in code, such as Terraform plans, CloudFormation templates or Kubernetes manifests, can be checked before it is applied. The OPA ecosystem includes Conftest for testing configuration files against Rego policies, and OPA documents integrations for Terraform and other tools. Typical policies: storage must be encrypted, buckets must not be public, resources must carry cost-centre tags, databases must have backups enabled and only approved regions may be used. Running these checks in pull requests gives developers fast feedback in the place they work.

## Application Authorisation

OPA can also make authorisation decisions inside applications: a service sends the user, action and resource as input and receives an allow or deny decision, possibly with reasons. This centralises complex authorisation rules, such as "refunds above a threshold require a supervisor in the same region", outside application code. Consider latency and availability: OPA is often deployed as a sidecar or library close to the service so decisions are fast and do not depend on a remote call. For simple role checks, application-level authorisation may be sufficient; OPA pays off when rules are complex, shared across services or must be audited.

## A First Policy Set

Teams often ask where to start. The following set covers common requirements and is rarely controversial:

| Domain | Policy | Why it matters |
|---|---|---|
| Containers | Images only from approved registries | Prevents unvetted software reaching production |
| Containers | No privileged containers or host access | Limits the impact of a compromised workload |
| Kubernetes | Resource requests and limits required | Protects cluster stability and cost |
| Kubernetes | Owner and team labels required | Supports incident response and cost allocation |
| Cloud | Storage buckets not publicly accessible | Prevents data leaks |
| Cloud | Encryption at rest enabled for databases and storage | Common regulatory and contractual requirement |
| Cloud | Resources only in approved regions | Data residency obligations |
| Pipelines | Production deployments only from protected branches | Change control |

Starting with eight well-tested policies and enforcing them consistently delivers more value than writing a hundred policies that remain in audit mode forever.

## Using External Data in Decisions

Many policies need context beyond the input: lists of approved registries, team ownership, data classifications, exception records or user roles. OPA evaluates input against policies and data, according to its documentation, and data can be distributed with policies or loaded from external sources. Keep such data in version-controlled files or authoritative systems, refresh it predictably and make sure every enforcement point uses the same version. Stale data, such as an outdated list of approved regions, produces wrong decisions that undermine trust in the whole approach.

## Expanding to New Domains

Once the basics work, the same engine can cover more domains. OPA's documentation lists use cases ranging from CI/CD pipelines, Terraform and Docker to HTTP and GraphQL APIs, Kafka, SSH and sudo access, and even tool calling by AI agents. The last example is increasingly relevant: organisations deploying AI agents that can call internal tools need rules about which agent may perform which action with which data. Expressing those rules as code, with the same testing and logging as other policies, brings AI automation under the same governance as the rest of the platform.

## Testing and Versioning Policies

Policies are code and deserve the same discipline:

- Store policies in version control with review and approval.
- Write unit tests for each policy with compliant and non-compliant inputs; OPA documents policy testing as part of its core features.
- Run tests in CI for every change.
- Version and distribute policies consistently to all enforcement points, for example as bundles.
- Keep a changelog so teams know when rules change.

A broken policy can block all deployments, so test thoroughly and roll out policy changes as carefully as application changes.

## Audit and Evidence

For regulated organisations, policy as code transforms audits. Decision logs record which inputs were evaluated, which policy version applied and what the result was. Gatekeeper's audit functionality reports existing resources that violate current policies. Together they provide continuous evidence that controls are operating, instead of screenshots collected once a quarter. Map policies to control frameworks your auditors use, so evidence can be presented per control.

## Rolling Out Without Blocking Teams

Introducing enforcement abruptly breaks deployments and creates resentment. A gradual rollout works better:

1. **Inventory rules** from security baselines, compliance requirements and standards.
2. **Write policies and tests**, starting with high-impact, uncontroversial rules.
3. **Run in audit mode** to see how many existing resources would violate them.
4. **Warn** in pipelines and admission control, with clear messages and documentation links.
5. **Fix existing violations** together with teams.
6. **Enforce** once violations are low, with a documented exception process.
7. **Review** policies regularly as systems and requirements change.

Clear violation messages are crucial: "Container image must come from registry.example.nl; see the platform documentation" is actionable, while "denied by policy" is not.

## Exceptions

Some violations are justified: a legacy component that cannot yet meet a standard, a temporary experiment or a vendor product with fixed configuration. Provide an exception mechanism with an owner, a reason, an expiry date and approval, implemented as data the policies can read. Expired exceptions automatically become violations again. This keeps exceptions visible and temporary.

## Governance

Who writes and approves policies? A common model: the security or platform team owns the policy framework and core policies, compliance and risk define requirements, and product teams can propose changes through pull requests. Policies affecting many teams should be announced in advance with migration time. The CNCF platforms white paper describes "secure by default" as an attribute of good platforms; policy as code is how many platforms implement it.

## Performance and Reliability

Policy evaluation is usually fast, but enforcement points are in the critical path. Monitor decision latency, size policies and data sensibly, and decide what happens if the policy engine is unavailable: fail closed for security-critical decisions, or fail open with alerts for less critical ones. For admission control, ensure the policy controller is highly available, because an unavailable controller can block deployments.

## Beyond OPA

OPA is not the only option. Kubernetes has built-in mechanisms for validating admission policies, and cloud providers offer their own policy services. Some teams prefer tools with policies written in familiar languages. OPA's strength is a single language and engine across many domains. Evaluate based on where you need enforcement, the skills of your team and how important consistency across domains is.

## A Worked Example: Payments Platform Controls

Return to the payments company. The platform team inventories rules from the security baseline and auditor findings and starts with five: approved registries, resource limits, no privileged containers, no public buckets and encrypted databases. Policies are written in Rego with unit tests, checked in pull requests with Conftest and enforced in Kubernetes with Gatekeeper, first in audit mode. Existing violations are fixed over six weeks, then enforcement is switched on, with an exception process for one legacy component. Refund approval rules move into an OPA policy called by the refund service, with decisions logged. At the next audit, evidence consists of policy code, test results, decision logs and Gatekeeper audit reports rather than days of manual collection.

## Common Mistakes

- Enforcing policies immediately without an audit phase.
- Writing policies without tests.
- Cryptic violation messages that do not explain the fix.
- No exception process, so teams find workarounds.
- Policies that diverge between CI and production enforcement.
- Treating policy as code as a security team project without involving product teams.
- Forgetting the availability of the policy engine in critical paths.

## How Manifera Implements Policy as Code

Manifera helps organisations automate security and compliance: policy inventories, Rego policies with tests, CI/CD checks for infrastructure as code, Kubernetes admission control with Gatekeeper, application authorisation with OPA and audit evidence pipelines. Our engineers in Ho Chi Minh City implement these controls in the platforms and products we build, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Security lead) What is policy as code?

Writing security, compliance and operational rules as versioned, tested code that is evaluated automatically wherever decisions are made.

### (Scenario: Platform engineer) Should we use plain OPA or Gatekeeper for Kubernetes?

OPA's documentation recommends Gatekeeper for Kubernetes admission control; plain OPA fits when you need its management features.

### (Scenario: Developer) Will policies block my deployments?

Only after an audit and warning phase. Good policies explain violations and how to fix them, and catch issues early in CI.

### (Scenario: Compliance officer) How does this help audits?

Policy code, tests, decision logs and audit reports provide continuous evidence that controls work.

### (Scenario: CTO) Can OPA handle application authorisation?

Yes, especially for complex or shared rules. Deploy it close to services for low latency.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Security lead) What is policy as code?", "acceptedAnswer": {"@type": "Answer", "text": "Rules as versioned, tested code evaluated automatically."}},
    {"@type": "Question", "name": "(Scenario: Platform engineer) Should we use plain OPA or Gatekeeper for Kubernetes?", "acceptedAnswer": {"@type": "Answer", "text": "Gatekeeper is recommended for admission control."}},
    {"@type": "Question", "name": "(Scenario: Developer) Will policies block my deployments?", "acceptedAnswer": {"@type": "Answer", "text": "Only after audit and warning phases, with clear messages."}},
    {"@type": "Question", "name": "(Scenario: Compliance officer) How does this help audits?", "acceptedAnswer": {"@type": "Answer", "text": "Code, tests and decision logs give continuous evidence."}},
    {"@type": "Question", "name": "(Scenario: CTO) Can OPA handle application authorisation?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, for complex or shared rules."}}
  ]
}
</script>
