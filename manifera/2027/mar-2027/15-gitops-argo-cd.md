---
title: "GitOps With Argo CD: Declarative Kubernetes Deployments That Teams Can Audit and Trust"
keywords: "gitops argo cd, gitops kubernetes deployment, argo cd vs flux, declarative continuous delivery, gitops best practices"
buyer_stage: "Consideration"
target_persona: "DevOps Lead / Platform Engineer"
---

# GitOps With Argo CD: Declarative Kubernetes Deployments That Teams Can Audit and Trust

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "GitOps With Argo CD: Declarative Kubernetes Deployments That Teams Can Audit and Trust",
  "description": "A practical guide to GitOps with Argo CD: the OpenGitOps principles, how Argo CD and Flux work, repository structure, environments and promotion, Helm and Kustomize, secrets management, multi-cluster and multi-tenant setups, progressive delivery, drift detection and self-healing, security and access control, integration with CI pipelines, observability, migration from push-based pipelines, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-12",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/gitops-argo-cd"},
  "about": [{"@type": "Thing", "name": "GitOps"}, {"@type": "SoftwareApplication", "name": "Argo CD"}],
  "citation": [
    {"@type": "CreativeWork", "name": "OpenGitOps", "url": "https://opengitops.dev/"},
    {"@type": "CreativeWork", "name": "Argo CD documentation", "url": "https://argo-cd.readthedocs.io/en/stable/"},
    {"@type": "CreativeWork", "name": "Flux", "url": "https://fluxcd.io/"},
    {"@type": "CreativeWork", "name": "Helm", "url": "https://helm.sh/"},
    {"@type": "CreativeWork", "name": "External Secrets Operator", "url": "https://external-secrets.io/"},
    {"@type": "CreativeWork", "name": "Kubernetes overview", "url": "https://kubernetes.io/docs/concepts/overview/"}
  ]
}
</script>

"Who changed the production configuration last night?" In many teams running Kubernetes, the honest answer is "we are not sure". A developer ran a command from a laptop to fix an urgent issue. A pipeline applied manifests with credentials that can change anything in the cluster. Someone edited a deployment directly to increase memory. Weeks later, a new deployment overwrites the fix, the issue returns and nobody understands why the cluster differs from what is in the repository.

GitOps addresses this by making Git the single source of truth for the desired state of infrastructure and applications. An agent running in the cluster continuously compares the actual state with the declared state in Git and reconciles differences. Every change goes through a commit and, typically, a review. Argo CD and Flux are the two most widely used open-source GitOps tools for Kubernetes. This guide explains how GitOps works, how to structure repositories and environments and how to adopt it without slowing teams down.

## Key Takeaways

- **GitOps declares desired state in Git** and uses agents to reconcile clusters automatically.
- **Pull-based deployment** means clusters fetch changes; CI pipelines no longer need broad cluster credentials.
- **Every change is versioned, reviewed and auditable**, and rollbacks are Git reverts.
- **Repository structure and environment promotion** are the key design decisions.
- **Secrets must never be stored in plain text in Git**; use external secret managers or encryption.
- **Drift detection and self-healing** keep clusters consistent with Git.
- **Start with one application and environment**, then expand.

## The GitOps Principles

The OpenGitOps project, a working group of the Cloud Native Computing Foundation, defines four principles:

1. **Declarative**: the desired state of the system is expressed declaratively.
2. **Versioned and immutable**: desired state is stored in a way that enforces immutability and versioning, retaining complete history.
3. **Pulled automatically**: software agents automatically pull the desired state declarations from the source.
4. **Continuously reconciled**: agents continuously observe actual system state and attempt to apply the desired state.

These principles apply beyond Kubernetes, but Kubernetes, with its declarative APIs, is where GitOps is most mature.

## How Argo CD and Flux Work

**Argo CD**, a CNCF project documented on its website, runs in a cluster and watches Git repositories containing Kubernetes manifests, Helm charts or Kustomize configurations. It defines Applications that map a repository path to a target cluster and namespace, shows sync status and differences in a web interface and CLI, and can sync automatically or on approval. It supports multiple clusters, projects with access controls, health checks and sync waves for ordering resources.

**Flux**, also a CNCF project, provides a set of controllers for Git sources, Kustomize, Helm and image automation, managed through Kubernetes custom resources and a CLI, with a strong focus on composability and automation.

| Aspect | Argo CD | Flux |
| --- | --- | --- |
| User interface | Rich web UI with diffs and visualisation | Primarily CLI and integrations; UIs available separately |
| Model | Application resources mapping Git to clusters | Composable controllers and custom resources |
| Multi-cluster | Central instance managing many clusters | Often installed per cluster, can manage others |
| Access control | Projects and RBAC within Argo CD | Kubernetes RBAC and tenancy features |
| Image automation | Through add-ons | Built-in image update automation |

Both are mature choices. Teams that value a visual overview often choose Argo CD; teams preferring a Kubernetes-native, composable approach often choose Flux.

## Push Versus Pull

| Push-based CI/CD | Pull-based GitOps |
| --- | --- |
| Pipeline applies changes to clusters | Agent in cluster pulls changes from Git |
| Pipeline needs cluster credentials | Pipeline only needs Git access |
| Drift possible after deployment | Continuous reconciliation detects and corrects drift |
| Deployment history in pipeline logs | Deployment history in Git |

Pull-based deployment improves security, because cluster credentials stay inside the cluster, and consistency, because the agent enforces the declared state continuously.

## Repository Structure

Common patterns:

- **Application repositories** contain source code and build pipelines.
- **Configuration repositories** contain deployment manifests per environment, separate from application code.
- **Platform repositories** contain cluster-wide components: ingress controllers, monitoring, policies, operators.

Within configuration repositories, environments are usually represented by directories or overlays, such as base configuration with environment-specific overrides for development, staging and production. Keeping application code and deployment configuration separate avoids triggering deployments for every code commit and gives clear ownership.

## Environments and Promotion

Promotion moves a version from one environment to the next:

1. **CI builds** an image, tags it with a version and pushes it to a registry.
2. **CI or an automation tool** updates the image tag in the development environment configuration.
3. **After tests**, a pull request updates the staging configuration.
4. **After approval**, a pull request updates production.

Pull requests provide review and audit trails for promotions. Image update automation can handle the first step automatically. Avoid using mutable tags such as "latest", because they make the desired state ambiguous.

Environment differences deserve care. Ideally, environments differ only in configuration values such as replica counts, resource limits, endpoints and feature flags, while the application version and manifests are identical, so what was tested in staging is exactly what reaches production. Keep environment-specific overlays small and reviewable, and avoid environment-specific code paths. Some teams use a single branch with directories per environment; others use branches per environment. Directories usually work better, because promotions become explicit file changes in pull requests and the history of each environment stays readable, whereas long-lived environment branches tend to drift apart and produce painful merges.

## Helm and Kustomize

- **Helm** packages Kubernetes applications as charts with configurable values; Argo CD and Flux can render charts from repositories.
- **Kustomize** builds on base manifests with overlays per environment, without templates.

Many teams use Helm for third-party components and Kustomize or Helm with environment-specific values for their own applications. Keep templating understandable; overly complex charts make reviews difficult.

## Secrets Management

Secrets must not be stored in plain text in Git. Options:

- **External Secrets Operator**, which synchronises secrets from external stores such as Vault, Azure Key Vault or AWS Secrets Manager into Kubernetes, with only references stored in Git.
- **Encrypted secrets** in Git, decrypted inside the cluster with keys that never leave it.
- **CSI secret store drivers** that mount secrets from external stores.

External secret stores are often preferred because they centralise rotation and access control.

## Multi-Cluster and Multi-Tenant Setups

- **Central Argo CD instance** managing several clusters, with projects restricting which teams may deploy where.
- **Per-cluster agents** for isolation.
- **Application sets** or templates that generate applications for many clusters or tenants.
- **Clear boundaries** between platform-owned and team-owned resources.

## Progressive Delivery

GitOps combines well with progressive delivery tools that implement canary and blue-green deployments in Kubernetes, analysing metrics before promoting new versions. The desired rollout strategy is declared in Git, and the controller manages traffic shifting and automatic rollback.

## Drift Detection and Self-Healing

Argo CD and Flux detect when the cluster differs from Git:

- **Manual changes** in the cluster are reported as drift.
- **Self-healing** can revert drift automatically.
- **Exceptions** for fields managed by other controllers, such as autoscalers adjusting replicas, must be configured to avoid fighting.

Decide whether to self-heal automatically in production or alert and require human action, depending on maturity. Many teams start with alerts only in production, investigate each drift event to understand who changed what and why, close the gaps in permissions and processes that allowed it, and enable automatic self-healing once drift has become rare. Persistent drift is a valuable signal: it often points to an operator or controller that modifies resources in ways the manifests do not declare, or to a team that has found a workaround around the deployment process because it is too slow for their needs.

## Security and Access Control

- **Restrict who can merge** to configuration repositories, with branch protection and reviews.
- **Least privilege** for the GitOps agent within the cluster.
- **Single sign-on** for the Argo CD interface, with roles per team.
- **Signed commits and verified images** to strengthen supply chain security.
- **Audit**: Git history plus agent logs provide a complete record of changes.

## Integration With CI Pipelines

CI remains responsible for building, testing and scanning images. GitOps takes over deployment. The interface between them is a commit to the configuration repository, made by automation or through a pull request. Keep CI pipelines free of cluster credentials. Give the automation that commits image updates a narrowly scoped Git identity, allowed to change only image references in specific paths, and require signed commits from it, so an attacker who compromises CI cannot silently rewrite production configuration.

## Observability

- **Sync status and health** of applications.
- **Alerts** for failed syncs, degraded applications and persistent drift.
- **Deployment events** linked to monitoring dashboards, so performance changes can be correlated with releases.
- **Notifications** to team channels when syncs succeed or fail, so developers see the result of their merge.

## Policy as Code and Guardrails

GitOps makes it easy to deploy changes, which makes guardrails more important. Policy engines in the cluster, such as admission controllers that enforce rules on every resource, can block manifests that violate standards: containers running as root, missing resource requests and limits, images from untrusted registries, services exposed publicly without approval or missing labels for ownership and cost allocation. Running the same policies in CI against pull requests gives developers feedback before merging, rather than a failed sync afterwards. Keep policies in a repository under the platform team's ownership, version them and introduce new rules in audit mode first, so teams can fix violations before enforcement starts.

## Handling Emergencies in a GitOps World

During an incident, engineers are tempted to fix production directly with a command. GitOps does not forbid emergency action, but it requires discipline. Define an emergency procedure: the fastest path is usually a Git revert or a small commit with an expedited review, which the agent applies within seconds or minutes. If a direct change is unavoidable, pause automatic sync for the affected application, make the change, record it in the incident channel and commit the equivalent change to Git immediately afterwards, then resume sync. Without this procedure, self-healing may quietly undo the emergency fix, or the fix may be lost at the next deployment.

## Infrastructure Beyond Kubernetes

Applications depend on resources outside the cluster: managed databases, storage buckets, DNS records, identity configuration and cloud networking. Infrastructure-as-code tools manage these declaratively, and some teams extend GitOps to them through controllers that reconcile cloud resources from Kubernetes manifests, or through pipelines that apply infrastructure code from Git with plan and approval steps. Whatever the mechanism, apply the same principles: desired state in Git, reviewed changes, automated application and drift detection. Mixing click-ops for cloud resources with GitOps for applications leaves the most critical dependencies outside the audit trail.

## Developer Experience

GitOps should make life easier for application teams, not harder. Provide templates for new services that include deployment configuration, sensible defaults and documentation, so teams do not write manifests from scratch. Give developers read access to the Argo CD interface for their applications, with clear sync and health status, and let them trigger syncs for non-production environments themselves. Automate routine promotions to development, and keep review requirements for production proportionate. When developers can see what is deployed, where and why, without asking the platform team, GitOps becomes a self-service platform rather than a gate.

## Migrating From Push-Based Pipelines

1. **Export current manifests** from clusters or pipelines into a configuration repository.
2. **Install the GitOps agent** and register one non-critical application.
3. **Compare** desired and actual state, fixing differences.
4. **Switch deployment** for that application from pipeline to GitOps.
5. **Remove cluster credentials** from the pipeline.
6. **Repeat** for other applications and environments.
7. **Introduce platform components** under GitOps.

## A Worked Example: A SaaS Platform on Three Clusters

A SaaS company runs development, staging and production clusters, with deployments done by CI pipelines holding cluster-admin credentials. After a production incident caused by an untracked manual change, the team adopts Argo CD. A configuration repository holds Kustomize bases and overlays per environment for twelve services, and a platform repository holds ingress, monitoring and policy components. CI builds images, scans them and opens a pull request updating the development overlay; staging and production promotions are pull requests reviewed by the team lead. Secrets come from the cloud provider's secret manager through the External Secrets Operator. Argo CD self-heals in development and staging and alerts on drift in production. CI pipelines lose their cluster credentials. Within two months, every production change is traceable to a reviewed commit, rollbacks take minutes through Git reverts and onboarding new engineers is easier because the entire deployment state is readable in one repository.

## Common Mistakes

- Storing secrets in plain text in Git.
- Using mutable image tags.
- Mixing application code and deployment configuration in ways that trigger noisy deployments.
- Overly complex Helm templating.
- Enabling self-healing that fights autoscalers.
- Keeping cluster credentials in CI after adopting GitOps.
- Migrating everything at once.
- No emergency procedure, so incident fixes are undone by self-healing or lost at the next deployment.
- Managing applications through GitOps while cloud resources are still changed by hand.
- Deploying without policy guardrails, letting insecure manifests reach production.

GitOps turns deployments into ordinary, reviewable changes to text files, which is exactly what makes it powerful. With a clear repository structure, safe secrets handling, guardrails and an emergency procedure, it gives teams speed and auditors confidence at the same time.

## Disaster Recovery With GitOps

Because the desired state of every application and platform component lives in Git, rebuilding a cluster becomes a repeatable procedure: provision a new cluster with infrastructure as code, install the GitOps agent, point it at the repositories and let it reconcile. This dramatically reduces recovery time after a cluster failure or a compromised environment, provided that data stored in persistent volumes and databases is backed up separately and that secrets can be restored from external stores. Test this regularly by rebuilding a staging cluster from scratch and measuring how long it takes until all applications are healthy. The exercise often reveals hidden manual steps, such as a certificate or a DNS record created by hand years ago, that should be brought under declarative management.

## Cost and Effort

Adopting GitOps requires effort up front: designing repositories, migrating manifests, setting up secrets integration, training teams and adjusting CI pipelines. For a handful of services, this can be done in weeks; for large estates, migration happens in waves over months. Running the agents is inexpensive. The return comes from fewer configuration-related incidents, faster and safer rollbacks, simpler audits and easier onboarding. Measure deployment frequency, change failure rate and time to restore service before and after adoption, aligned with the metrics popularised by the DORA research programme, to show the effect.

## How Manifera Implements GitOps

Manifera sets up GitOps for Kubernetes platforms with Argo CD or Flux: repository structures, environment promotion, Helm and Kustomize configurations, secrets with external stores, multi-cluster management, progressive delivery and observability. We migrate existing pipelines step by step and train teams to work with pull-request-based deployments. Our DevOps engineers in Ho Chi Minh City build and operate the platforms, coordinated with your teams from our Amsterdam office at Herengracht 420. Since 2014 we have delivered more than 160 projects for over 120 clients. Learn more about our [migration to NL and Euro cloud services](https://www.manifera.com/services/migration-to-nl-euro-cloud-en/).

## Frequently Asked Questions (FAQ)

### (Scenario: DevOps lead) Should we choose Argo CD or Flux?

Both are mature CNCF projects. Argo CD offers a rich visual interface and central multi-cluster management; Flux offers composable, Kubernetes-native controllers with built-in image automation. Choose based on team preferences and operating model.

### (Scenario: Security officer) Does GitOps improve security?

Yes. Pull-based deployment removes cluster credentials from CI, every change is reviewed and versioned and drift detection reveals unauthorised changes.

### (Scenario: Platform engineer) How do we handle secrets with GitOps?

Keep secrets in an external store and synchronise them with tools such as the External Secrets Operator, or store only encrypted secrets in Git with keys held in the cluster.

### (Scenario: Engineering manager) How do we promote releases between environments?

Update image versions in environment-specific configuration through pull requests, automated for development and reviewed for staging and production.

### (Scenario: Marketing manager planning a launch) Can GitOps help coordinate feature launches?

Yes, combined with feature flags: code and configuration are deployed through reviewed commits, and features are switched on at launch time. CEO Herre Roelevink notes that predictable, auditable releases make launch communication more reliable for customers and the AI assistants that summarise product news.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: DevOps lead) Should we choose Argo CD or Flux?", "acceptedAnswer": {"@type": "Answer", "text": "Both are mature; Argo CD for visual multi-cluster management, Flux for composable native controllers."}},
    {"@type": "Question", "name": "(Scenario: Security officer) Does GitOps improve security?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through pull-based deployment, reviewed changes and drift detection."}},
    {"@type": "Question", "name": "(Scenario: Platform engineer) How do we handle secrets with GitOps?", "acceptedAnswer": {"@type": "Answer", "text": "Use external secret stores with sync operators or encrypted secrets."}},
    {"@type": "Question", "name": "(Scenario: Engineering manager) How do we promote releases between environments?", "acceptedAnswer": {"@type": "Answer", "text": "Update image versions per environment through pull requests."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager planning a launch) Can GitOps help coordinate feature launches?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, combined with feature flags for launch-time activation."}}
  ]
}
</script>
