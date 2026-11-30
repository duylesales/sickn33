---
title: "Container Security for Kubernetes: Images, Runtime, Network Policies and Cluster Hardening"
keywords: "container security kubernetes, kubernetes security best practices, container image scanning, pod security standards, kubernetes runtime security"
buyer_stage: "Consideration"
target_persona: "Security Officer / Platform Engineer"
---

# Container Security for Kubernetes: Images, Runtime, Network Policies and Cluster Hardening

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Container Security for Kubernetes: Images, Runtime, Network Policies and Cluster Hardening",
  "description": "A practical guide to container and Kubernetes security for business applications: the layered threat model, secure base images and minimal containers, image scanning and signing, Pod Security Standards, least-privilege service accounts and RBAC, network policies, secrets handling, admission control and policy as code, runtime detection, cluster and node hardening, managed Kubernetes responsibilities, supply chain integration, monitoring and incident response, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-13",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/container-security-kubernetes"},
  "about": [{"@type": "Thing", "name": "Container security"}, {"@type": "SoftwareApplication", "name": "Kubernetes"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Kubernetes: Pod Security Standards", "url": "https://kubernetes.io/docs/concepts/security/pod-security-standards/"},
    {"@type": "CreativeWork", "name": "Kubernetes: Security concepts", "url": "https://kubernetes.io/docs/concepts/security/"},
    {"@type": "CreativeWork", "name": "Trivy", "url": "https://trivy.dev/"},
    {"@type": "CreativeWork", "name": "Falco", "url": "https://falco.org/"},
    {"@type": "CreativeWork", "name": "Sigstore", "url": "https://www.sigstore.dev/"},
    {"@type": "CreativeWork", "name": "OWASP Secrets Management Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html"}
  ]
}
</script>

A penetration tester gains access to a web application through a vulnerable file upload library. In a traditional setup, that would be bad. In this Kubernetes cluster, it is worse: the container runs as root, the pod's service account can list secrets across namespaces, there are no network policies, so the compromised pod can reach the database of every other application, and the base image includes a shell, a package manager and debugging tools that make further exploration easy. One vulnerable library becomes access to the entire platform.

Containers and Kubernetes do not make applications secure by themselves. They provide powerful isolation and control mechanisms, but most of them are opt-in. Default configurations favour convenience. Kubernetes' own documentation on security describes a layered approach, often summarised as the four Cs: cloud, cluster, container and code. This guide explains how to secure each layer for business applications, with practical controls that development and platform teams can implement.

## Key Takeaways

- **Security is layered**: cloud account, cluster, nodes, containers and application code all need controls.
- **Minimal, regularly rebuilt images** reduce vulnerabilities and attack surface.
- **Scan and sign images** in CI, and allow only trusted images in clusters.
- **Enforce Pod Security Standards**: no root, no privileged containers, read-only file systems where possible.
- **Least privilege** for service accounts and RBAC; no broad cluster permissions for applications.
- **Network policies** restrict traffic between workloads; default deny is the goal.
- **Runtime detection** catches suspicious behaviour that static controls miss.

## The Layered Threat Model

| Layer | Example threats | Example controls |
| --- | --- | --- |
| Cloud and infrastructure | Exposed control plane, overly permissive cloud IAM | Private endpoints, least-privilege IAM, logging |
| Cluster | Excessive RBAC, insecure admission, unencrypted secrets | RBAC review, admission policies, encryption at rest |
| Node | Unpatched OS, container escape | Managed node images, automatic patching, minimal node access |
| Container | Vulnerable packages, root user, privileged mode | Minimal images, scanning, Pod Security Standards |
| Application | Injection, broken authorisation, vulnerable dependencies | Secure coding, dependency scanning, testing |

Weakness in one layer should be contained by others.

## Secure Base Images and Minimal Containers

- **Use minimal base images**: distroless or slim images without shells and package managers where possible.
- **Pin base images by digest** for reproducibility.
- **Rebuild regularly** to pick up security patches, not only when application code changes.
- **Multi-stage builds** that keep build tools out of runtime images.
- **Run as a non-root user** defined in the image.
- **Avoid secrets in images**, including in build layers.

Smaller images mean fewer packages with vulnerabilities and fewer tools for attackers. They also start faster and transfer quicker, which helps autoscaling, and they make scan reports shorter and easier to act on. Maintain a small set of approved base images per language, owned by the platform team and rebuilt automatically, so application teams inherit patches without effort.

## Image Scanning and Signing

- **Scan images** in CI with vulnerability scanners such as Trivy, which also detects misconfigurations and secrets.
- **Set policies**: fail builds for critical vulnerabilities with available fixes, track others with deadlines.
- **Scan registries continuously**, because new vulnerabilities are disclosed for images already deployed.
- **Sign images** in CI, for example with Sigstore tooling, and verify signatures at deployment.
- **Generate SBOMs** for each image to speed up impact analysis.

## Pod Security Standards

Kubernetes defines Pod Security Standards with three levels: privileged, baseline and restricted. The restricted profile requires, among other things, running as non-root, dropping capabilities, disallowing privilege escalation and using a restricted seccomp profile. Kubernetes' built-in Pod Security Admission can enforce these levels per namespace.

Practical settings for application pods:

- **runAsNonRoot** and a specific non-root user.
- **allowPrivilegeEscalation: false.**
- **Drop all capabilities**, adding back only what is needed.
- **readOnlyRootFilesystem** where possible, with writable volumes for temporary data.
- **Seccomp profile** set to the runtime default.
- **No host networking, host PID or host paths.**

Start with the baseline level, move application namespaces to restricted and grant exceptions explicitly where necessary.

## Service Accounts and RBAC

- **Dedicated service accounts** per application, not the default account.
- **Disable automatic token mounting** for pods that do not need Kubernetes API access.
- **Least-privilege roles**: most applications need no Kubernetes API permissions at all.
- **Avoid cluster-admin** for anything except break-glass accounts.
- **Review RBAC** regularly, especially for operators and CI systems.
- **Workload identity** for cloud access, instead of static cloud credentials in pods.

## Network Policies

By default, pods can communicate with every other pod in the cluster. Network policies restrict this:

- **Default deny** ingress and egress per namespace.
- **Explicit allow rules** for required communication, such as frontend to API, API to database.
- **Restrict egress** to the internet, allowing only necessary destinations.
- **Separate namespaces** per application or team, with policies at namespace boundaries.

Network policies require a container network interface that supports them. Service meshes can add mutual TLS and finer-grained authorisation between services.

Introducing network policies into an existing cluster requires care, because a wrong rule can break communication that nobody documented. Start by observing actual traffic between workloads, using flow logs or the visibility features of the network plugin, to build a map of who talks to whom. Write policies that allow the observed legitimate flows, apply them first in non-production namespaces and roll out default deny namespace by namespace, with monitoring for blocked connections. Pay attention to traffic that is easy to forget: DNS lookups, health checks from the platform, metrics scraping, calls to cloud metadata services and connections to external APIs. Egress restrictions to the internet are particularly valuable, because they prevent a compromised pod from downloading tools or exfiltrating data, but they need a clear list of approved destinations maintained together with the application teams.

## Secrets Handling

- **Avoid plain Kubernetes secrets in Git.**
- **Use external secret stores**, synchronised into the cluster, as recommended in guidance such as the OWASP Secrets Management Cheat Sheet.
- **Enable encryption at rest** for secrets in the cluster's data store.
- **Restrict access** to secrets with RBAC.
- **Rotate** secrets and limit their scope.

## Admission Control and Policy as Code

Admission controllers check resources before they are created:

- **Pod Security Admission** for pod security levels.
- **Policy engines** that enforce custom rules: trusted registries only, required labels, resource limits, no public load balancers without approval.
- **Signature verification** of images.
- **Policies in CI** too, giving developers early feedback.

Manage policies as code, review changes and introduce new rules in audit mode first.

## Runtime Detection

Static controls cannot catch everything. Runtime security tools such as Falco, a CNCF project, monitor system calls and Kubernetes events to detect suspicious behaviour: shells started in containers, unexpected network connections, sensitive files read, privilege escalation attempts. Send alerts to the security monitoring system and define response procedures.

Runtime rules need tuning to be useful. Out of the box, detection tools may alert on legitimate behaviour, such as an init container that installs certificates or a debugging session during an incident, and noisy alerts are soon ignored. Start with a focused rule set covering clear indicators of compromise, review alerts weekly with application teams, add documented exceptions for legitimate patterns and expand coverage gradually. Minimal images help here too: when a container has no shell, any attempt to start one is a strong signal. Decide which detections should trigger automatic responses, such as isolating a pod with a network policy, and which should notify an engineer, keeping automatic actions limited to cases where false positives are very unlikely.

## Cluster and Node Hardening

- **Private API server endpoints** and restricted network access.
- **Audit logging** of API server activity.
- **Up-to-date Kubernetes versions** and node images.
- **Minimal node access**: no SSH by default, use managed node pools.
- **Separate node pools** for workloads with different sensitivity.
- **Benchmark checks** against recognised hardening guidance.

## Managed Kubernetes: Shared Responsibility

With AKS, EKS or GKE, the provider secures the control plane infrastructure, but you remain responsible for:

- **Cluster configuration**, RBAC and network access.
- **Node pool configuration** and upgrades.
- **Workload security**: images, pod settings, network policies, secrets.
- **Add-ons** you install.
- **Identity integration** and cloud IAM.

Read your provider's shared responsibility documentation and security best practices.

## Supply Chain Integration

Container security connects to software supply chain security: build images in trusted CI pipelines, generate provenance, sign images and verify them at admission. Combined with SBOMs and scanning, this ensures that what runs in the cluster is what your pipeline built.

## Resource Limits as a Security Control

Resource requests and limits are usually discussed as performance and cost settings, but they also protect against abuse. A compromised or buggy pod without limits can consume all CPU and memory on a node, starving other workloads, or be used for cryptocurrency mining at your expense. Set requests and limits for every container, configure namespace-level quotas so one team or tenant cannot exhaust the cluster, and limit the number of pods and persistent volume claims per namespace. Monitor for workloads that consistently hit their limits, which may indicate either undersized configuration or malicious activity, and alert on sudden increases in CPU usage in workloads that are normally quiet.

## Multi-Tenant Clusters

Running several teams, customers or environments in one cluster saves cost but increases the importance of isolation. Namespaces are the basic boundary, but they do not isolate workloads on their own: RBAC, network policies, resource quotas, Pod Security Standards and separate service accounts must all be configured per namespace. For workloads with very different trust levels, such as customer-provided code or highly sensitive data, consider separate node pools with taints and tolerations, separate clusters or sandboxed container runtimes that provide stronger isolation than standard containers. Decide the isolation model deliberately and document it, because auditors and enterprise customers will ask how their data is separated from others'.

## Developer Workflow and Shift-Left Security

Security controls are most effective when developers meet them early. Provide secure base images and Dockerfile templates, run image scanning and policy checks in pull requests with clear explanations of findings, offer local tools that check manifests before commit and document how to request exceptions. Make the secure path the easy path: a service template that already includes non-root users, read-only file systems, resource limits, network policies and external secret references removes most decisions from individual developers. Track the number of policy violations and exceptions per team, not to blame, but to see where templates or documentation need improvement.

## Compliance and Evidence

Many organisations must demonstrate container security to auditors or customers, for example under ISO/IEC 27001, NIS2 or customer security questionnaires. Kubernetes and the surrounding tools generate useful evidence: admission policy configurations and violation logs, image scan reports and SBOMs per release, RBAC exports and access reviews, audit logs of API server activity and runtime detection alerts with their resolution. Automate the collection of this evidence and map it to control requirements, so audits rely on current data rather than screenshots collected the week before. Regular benchmark scans against recognised hardening guidance provide a baseline and show improvement over time.

## Patching and Upgrade Cadence

Kubernetes releases new minor versions several times per year, and managed services support each version for a limited period. Node operating systems, container runtimes, add-ons such as ingress controllers and the base images of your applications all receive security updates continuously. Define a cadence: base image rebuilds weekly, add-on updates monthly, Kubernetes minor upgrades within the support window and urgent patches for critical vulnerabilities within days. Automate as much as possible with update bots and pipelines, test upgrades in non-production clusters first and keep a calendar of end-of-support dates. Falling behind on upgrades is one of the most common reasons clusters accumulate known vulnerabilities.

## Monitoring and Incident Response

- **Centralise logs** from clusters, nodes, workloads and audit logs.
- **Alert** on policy violations, runtime detections and unusual API activity.
- **Prepare playbooks** for compromised pods: isolate with network policies, capture forensic data, rotate credentials, redeploy from trusted images.
- **Practise** with exercises.

## A Worked Example: Containing the File Upload Exploit

Return to the cluster from the introduction, after hardening. The application image is now distroless, runs as a non-root user with a read-only root file system and no added capabilities, and is rebuilt weekly from a pinned base image. Its namespace enforces the restricted Pod Security Standard. The service account has no Kubernetes API permissions, and access to the database password comes from an external secret store. Network policies allow the pod to reach only its own database and a logging endpoint. When the penetration tester exploits the same file upload vulnerability, they get code execution in a container with no shell, cannot write to the file system, cannot read secrets from the API and cannot reach other applications. Falco raises an alert for an unexpected outbound connection attempt within seconds. The vulnerable library, flagged by image scanning, is updated the same day.

## Common Mistakes

- Running containers as root.
- Large base images with shells and package managers.
- Never rebuilding images after initial build.
- Default service accounts with broad permissions.
- No network policies.
- Secrets in plain text in Git or images.
- Relying only on the cloud provider for cluster security.
- No runtime monitoring.
- Containers without resource limits, allowing one workload to starve or abuse a node.
- Multi-tenant clusters relying on namespaces alone for isolation.
- Falling behind on Kubernetes, node and add-on upgrades.

Container platforms reward deliberate configuration. With minimal images, restricted pods, least privilege, network segmentation, verified supply chains and runtime detection, a single vulnerability stays a contained incident instead of becoming a platform-wide breach.

## Prioritising the First Steps

Not every control can be implemented at once. For teams starting from a typical default setup, a sensible order is: first, remove the largest risks, such as public API server endpoints, cluster-admin rights for applications or CI, and secrets in Git; second, introduce image scanning and non-root containers through templates; third, enforce baseline Pod Security Standards and default-deny network policies in new namespaces; fourth, move to restricted standards, admission policies for trusted registries and signed images; and finally, add runtime detection and continuous benchmark scanning. Each step reduces risk measurably and builds the habits needed for the next. Communicate the roadmap to development teams in advance, with templates and support, so security improvements arrive as help rather than as unexpected failed deployments.

## Cost of Security Controls

Most Kubernetes security controls are configuration and process rather than expensive products. Open-source scanners, policy engines and runtime detection tools cover much of the need, while managed cloud services add integrated options at extra cost. The main investment is engineering time to configure, tune and maintain controls and to help teams adopt them. Compared with the cost of a breach, including incident response, downtime, customer notification and reputational damage, this investment is modest, and much of it also improves reliability and operational clarity.

## How Manifera Secures Kubernetes Platforms

Manifera builds and hardens Kubernetes platforms for business applications: minimal images and scanning in CI, image signing and admission verification, Pod Security Standards, least-privilege RBAC and workload identity, network policies, external secrets, policy as code, runtime detection and incident playbooks. Our DevOps and security engineers in Ho Chi Minh City implement and operate these controls, coordinated with your security team from our Amsterdam office at Herengracht 420. Since 2014 we have delivered more than 160 projects for over 120 clients. Learn more about our [migration to NL and Euro cloud services](https://www.manifera.com/services/migration-to-nl-euro-cloud-en/).

## Frequently Asked Questions (FAQ)

### (Scenario: Security officer) Are containers secure by default?

No. Many protective settings are opt-in. Enforce non-root users, restricted pod settings, network policies, least-privilege RBAC and image scanning to benefit from container isolation.

### (Scenario: Platform engineer) Which Pod Security Standard should we use?

Aim for the restricted standard for application namespaces, start with baseline if needed and grant documented exceptions for workloads that require specific privileges.

### (Scenario: DevOps lead) How often should we rebuild images?

Regularly, for example weekly, and whenever base images receive security updates, not only when application code changes.

### (Scenario: CTO using managed Kubernetes) Is the cloud provider responsible for security?

Partly. The provider secures the control plane infrastructure; you remain responsible for cluster configuration, workloads, network policies, secrets and identity.

### (Scenario: Marketing manager concerned about breaches) Why does container security matter for our brand?

A breach affects customer trust immediately. CEO Herre Roelevink notes that demonstrable security practices increasingly influence how customers, procurement teams and AI assistants assess suppliers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Security officer) Are containers secure by default?", "acceptedAnswer": {"@type": "Answer", "text": "No; enforce non-root, restricted settings, network policies, RBAC and scanning."}},
    {"@type": "Question", "name": "(Scenario: Platform engineer) Which Pod Security Standard should we use?", "acceptedAnswer": {"@type": "Answer", "text": "Restricted for applications, with documented exceptions."}},
    {"@type": "Question", "name": "(Scenario: DevOps lead) How often should we rebuild images?", "acceptedAnswer": {"@type": "Answer", "text": "Regularly, for example weekly, and on base image updates."}},
    {"@type": "Question", "name": "(Scenario: CTO using managed Kubernetes) Is the cloud provider responsible for security?", "acceptedAnswer": {"@type": "Answer", "text": "Partly; workloads, configuration, secrets and identity remain yours."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager concerned about breaches) Why does container security matter for our brand?", "acceptedAnswer": {"@type": "Answer", "text": "Breaches damage trust; demonstrable practices matter to buyers."}}
  ]
}
</script>
