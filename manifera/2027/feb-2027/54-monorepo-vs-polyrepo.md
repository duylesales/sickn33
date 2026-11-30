---
title: "Monorepo vs Polyrepo for Growing Engineering Teams: Nx, Turborepo and the Real Trade-Offs"
keywords: "monorepo vs polyrepo, monorepo tools nx turborepo, repository strategy for engineering teams, monorepo ci performance, code ownership monorepo"
buyer_stage: "Consideration"
target_persona: "Engineering Manager / Platform Lead"
---

# Monorepo vs Polyrepo for Growing Engineering Teams: Nx, Turborepo and the Real Trade-Offs

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Monorepo vs Polyrepo for Growing Engineering Teams: Nx, Turborepo and the Real Trade-Offs",
  "description": "A practical comparison of monorepo and polyrepo strategies for growing engineering teams: definitions, benefits and costs of each, code sharing and dependency management, CI performance with affected builds and caching, tooling such as Nx, Turborepo, pnpm workspaces and Bazel, ownership and access control, versioning and releases, working with external partners, migration paths, a worked example and a decision framework.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-27",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/monorepo-vs-polyrepo"},
  "about": [{"@type": "Thing", "name": "Monorepo"}, {"@type": "Thing", "name": "Source code management"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Google Research: Why Google Stores Billions of Lines of Code in a Single Repository", "url": "https://research.google/pubs/why-google-stores-billions-of-lines-of-code-in-a-single-repository/"},
    {"@type": "CreativeWork", "name": "Nx: Getting started", "url": "https://nx.dev/getting-started/intro"},
    {"@type": "CreativeWork", "name": "Turborepo documentation", "url": "https://turborepo.com/docs"},
    {"@type": "CreativeWork", "name": "pnpm workspaces", "url": "https://pnpm.io/workspaces"},
    {"@type": "CreativeWork", "name": "Bazel", "url": "https://bazel.build/"},
    {"@type": "CreativeWork", "name": "GitHub Docs: About code owners", "url": "https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners"}
  ]
}
</script>

A SaaS company started with three repositories: frontend, backend and infrastructure. Two years later it has thirty-seven. A shared validation library is copied into five of them in slightly different versions. Changing an API means opening pull requests in four repositories and merging them in the right order, with a short window in which production runs incompatible versions. New developers spend their first week figuring out which repositories they need and how to run them together. Someone suggests moving everything into one repository. Someone else warns that the CI pipeline will take an hour and that everyone will step on each other's toes.

Both are partly right. The choice between a monorepo, one repository containing many projects, and a polyrepo setup, with a repository per project or service, shapes how teams share code, change APIs, run CI and manage ownership. Google described the benefits and costs of its giant single repository in a well-known paper, and modern tools such as Nx, Turborepo and Bazel make monorepos practical for much smaller organisations. This guide explains the real trade-offs and helps you choose deliberately.

## Key Takeaways

- **A monorepo is not a monolith.** Many independently deployable services can live in one repository.
- **Monorepos make cross-project changes, code sharing and consistent tooling easier**, at the cost of needing good build tooling and ownership rules.
- **Polyrepos give strong isolation and simple per-repository pipelines**, at the cost of harder coordination and dependency drift.
- **CI performance in monorepos depends on affected builds and caching**, provided by tools such as Nx, Turborepo and Bazel.
- **Ownership and access control** are solvable in both models with code owners and permissions.
- **External partners and open-source components** may influence the structure.
- **Hybrid setups are common**: a monorepo per product or domain, separate repositories for truly independent systems.

## Definitions

- **Monorepo**: one version-controlled repository containing multiple projects, such as frontend apps, backend services, shared libraries and infrastructure code. Projects can still be built, tested and deployed independently.
- **Polyrepo**: each project lives in its own repository, with shared code published as packages and consumed through versioned dependencies.

Neither implies a particular architecture. A microservice system can live in a monorepo; a monolith can be split across repositories.

## Benefits of a Monorepo

- **Atomic changes across projects**: an API change, its consumers and shared types are updated in one pull request, reviewed and merged together.
- **Easy code sharing**: shared libraries are used directly from source, without publishing and version bumps.
- **Consistent tooling**: one set of linting, formatting, testing and build conventions.
- **Visibility**: developers can find and understand related code easily.
- **Simplified dependency management**: one version of third-party libraries across projects, reducing drift and security gaps.
- **Easier refactoring**: large-scale changes, such as renaming an API or upgrading a framework, happen in one place.

Google's paper on its single repository highlights benefits such as unified versioning, extensive code sharing, simplified dependency management and large-scale refactoring, while also describing the significant tooling investment that made it work at Google's scale.

## Costs of a Monorepo

- **Tooling requirements**: without affected builds and caching, CI times grow with the repository.
- **Repository size and performance** of version control operations, mainly an issue at very large scale.
- **Ownership boundaries** must be enforced explicitly.
- **Coupling risk**: easy code sharing can lead to tight coupling if module boundaries are not respected.
- **Access control**: giving partners access to only part of the code requires care.
- **Release discipline**: independent deployment requires tooling that knows which projects changed.

## Benefits of Polyrepos

- **Clear isolation**: each repository has its own pipeline, permissions and history.
- **Simple tooling per repository.**
- **Independent technology choices** per project.
- **Fine-grained access control** for partners and open source.
- **Smaller scope** for each team.

## Costs of Polyrepos

- **Cross-repository changes** require coordinated pull requests and releases.
- **Dependency drift**: different versions of shared libraries and third-party packages across repositories.
- **Duplicated tooling and configuration**, often diverging over time.
- **Harder discovery** of code and examples.
- **Publishing overhead** for shared libraries: versioning, registries and update chores.
- **Integration testing** across services is more complex.

## Comparison at a Glance

| Aspect | Monorepo | Polyrepo |
| --- | --- | --- |
| Cross-project changes | Atomic, one pull request | Coordinated across repositories |
| Code sharing | Direct from source | Published packages |
| Dependency consistency | Easier | Requires effort |
| CI complexity | Needs affected builds and caching | Simple per repository |
| Access control | Path-based, requires care | Per repository |
| Tooling consistency | Natural | Requires templates and discipline |
| Team autonomy | Shared standards | High per repository |
| Onboarding | One clone, one setup | Many repositories to learn |

## CI Performance: Affected Builds and Caching

The main technical challenge of monorepos is keeping CI fast. Modern tools solve this:

- **Dependency graph**: the tool knows which projects depend on which.
- **Affected commands**: only projects affected by a change are built and tested.
- **Local and remote caching**: results of previous builds and tests are reused when inputs have not changed.
- **Parallel execution** of independent tasks.

Nx, described in its documentation, provides project graphs, affected commands, caching and generators, with strong support for JavaScript and TypeScript ecosystems and plugins for other languages. Turborepo focuses on fast task running and caching for JavaScript and TypeScript monorepos. Bazel, originally from Google, offers hermetic, reproducible builds across many languages, suited to large, polyglot codebases but with a steeper learning curve. Package manager workspaces, such as pnpm workspaces, link local packages and manage dependencies efficiently.

With these tools, a change to one service triggers builds and tests for that service and its dependents only, keeping CI times proportional to the change rather than to the repository size.

## Ownership and Access Control

In a monorepo, ownership is defined by paths:

- **Code owners files**, supported by platforms such as GitHub, assign owners to directories and require their review for changes.
- **Branch protection** and required checks per path.
- **Module boundary rules** enforced by tools, preventing projects from importing internals of other projects.
- **Clear directory structure**: apps, services, libraries and tools, grouped by domain.

For partners who should see only part of the code, polyrepos or separate repositories for sensitive components may be simpler, although some platforms support finer-grained permissions.

## Versioning and Releases

- **Monorepos** can release projects independently, with tools that detect changes and version only affected packages, or release everything together for tightly coupled products.
- **Polyrepos** version each repository independently, requiring compatibility management between versions of services and libraries.

For services with APIs, contract testing and backward-compatible changes remain necessary in both models, because deployments are rarely perfectly simultaneous.

## Working With External Partners

When development partners contribute, consider:

- **Which code they need access to**, and whether separation is required by contract or security policy.
- **Consistent standards**: a monorepo naturally enforces shared tooling and conventions for all contributors.
- **Review responsibilities**: code owners ensure internal teams review changes in critical areas.

Many organisations working with offshore or nearshore partners find that a monorepo with clear ownership improves consistency, because partner developers use the same tooling and see the same examples.

## Polyglot Monorepos

Many organisations use more than one language: a TypeScript frontend, Java or .NET backend services, Python for data and AI, Terraform for infrastructure. A monorepo can hold all of them, but tooling matters more. JavaScript-centric tools handle TypeScript projects best and offer plugins or generic task running for other languages; Bazel is designed for polyglot builds with hermetic, reproducible results, at the cost of more configuration. A pragmatic approach is to group projects by language ecosystem within one repository, use each ecosystem's native build tool for compilation and testing and use a task runner on top to compute affected projects and orchestrate CI. Generated artefacts, such as API clients produced from OpenAPI specifications, bridge the languages and keep contracts in sync.

## Developer Experience in Practice

Whatever the structure, developers judge it by daily experience: how long it takes to clone and set up, how quickly tests run locally, how easy it is to find code and how often pipelines fail for unrelated reasons. In monorepos, invest in a single setup command, local caching, editor configurations that scale to many projects and clear documentation of the directory structure. In polyrepos, invest in templates for new repositories, a shared pipeline library, a service catalogue that lists every repository with its owner and purpose and automated dependency updates across repositories. Both models fail when developer experience is left to chance.

## Dependency Updates and Security

Keeping third-party dependencies current is a constant task. In a monorepo with a single version policy, one update applies everywhere, which makes security patches fast but means an upgrade must work for all projects at once. In polyrepos, each repository updates on its own schedule, which allows gradual upgrades but often leaves some repositories months behind, with known vulnerabilities. Automated update tools help in both models; in polyrepos, a dashboard that shows dependency freshness across all repositories prevents forgotten services from becoming the weakest link.

## Migration Paths

### Polyrepo to Monorepo

1. **Choose tooling** and define the directory structure.
2. **Import repositories with history** where valuable.
3. **Unify tooling** gradually: linting, formatting, testing, build.
4. **Replace published internal packages** with direct workspace dependencies.
5. **Set up affected builds and caching** in CI before the repository grows.
6. **Define code owners** and module boundaries.

### Monorepo to Polyrepo

Less common, but sometimes needed when a component is spun off, open-sourced or handed to another organisation. Extract the component with its history, publish shared dependencies as packages and set up its own pipeline.

## A Worked Example: Thirty-Seven Repositories Become Four

Return to the SaaS company from the introduction. An analysis shows that most repositories belong to one product: a web frontend, an admin frontend, a mobile app, a dozen backend services in TypeScript, shared libraries for validation, API clients and UI components, and infrastructure modules. A few repositories are genuinely independent: a legacy billing system maintained by another team, a public open-source SDK and the marketing website managed by an agency.

The company consolidates the product into one monorepo with Nx and pnpm workspaces, organised by domain. Shared libraries become workspace packages, and the five diverging copies of the validation library merge into one. API types are generated from service specifications into a shared package, so frontend and mobile consume the same types. CI runs only affected projects with remote caching; most pull requests finish in a few minutes. Code owners assign each domain to a team, and module boundary rules prevent services from importing each other's internals. The billing system, the SDK and the website stay in their own repositories. API changes that once took four coordinated pull requests now happen in one, and new developers clone one repository and run one command to start the product locally.

## Governance and Conventions

A monorepo concentrates decisions that polyrepos spread out: which tool versions, which lint rules, which folder structure, which test frameworks. A small platform or developer experience team, or a rotating group of senior engineers, should own these conventions, review proposals for changes and keep shared configuration healthy. Write down the rules that matter most: where new projects go, how shared libraries are created and deprecated, which dependencies require approval and how cross-team changes are coordinated. In polyrepos, the same governance is needed but harder to apply, so templates and shared pipeline definitions become the main levers. In both cases, lightweight architecture decision records capture why conventions exist, which prevents the same debates from recurring every few months.

## Measuring Whether the Setup Works

Track a few indicators: median CI time for pull requests, the share of pipeline runs that fail for reasons unrelated to the change, the time from merge to deployment, the number of coordinated multi-repository changes per month in polyrepos, cache hit rates in monorepos, the age of the oldest third-party dependencies and onboarding time for new developers. Review them with teams every quarter, together with a short developer survey that asks what slows people down most. The answers often point to specific, fixable problems, such as one flaky test suite or a missing cache configuration, that metrics alone do not reveal. Rising CI times or falling cache hit rates are early warnings that the repository structure or tooling needs attention.

## Large Files, Binary Assets and History

Some projects include design files, test fixtures, machine learning models or other large binaries. Storing them directly in Git bloats the repository and slows operations, especially in a monorepo where everyone clones everything. Use large file storage extensions or artefact repositories for binaries, keep generated files out of version control and consider partial or sparse checkouts for very large repositories. Decide early how much history to import when consolidating repositories; full history is valuable for blame and audits, but very old, irrelevant history can be archived instead.

## Decision Framework

Favour a monorepo when:

- Projects share code, types or APIs frequently.
- Cross-project changes are common.
- You want consistent tooling and dependency versions.
- You can invest in build tooling and ownership rules.

Favour polyrepos when:

- Projects are genuinely independent, with different lifecycles and teams.
- Strict access separation is required.
- Components are open source or delivered to third parties.
- Teams use very different technology stacks with little shared code.

Consider hybrid setups: a monorepo per product or domain, with separate repositories for independent systems.

## Common Mistakes

- Moving to a monorepo without affected builds and caching, then suffering slow CI.
- No code owners or module boundaries, leading to tight coupling.
- Splitting into many repositories too early, creating coordination overhead.
- Publishing internal libraries with manual versioning that nobody maintains.
- Assuming a monorepo forces a monolithic deployment.
- Ignoring access control requirements for partners or sensitive code.
- Committing large binaries directly to Git, slowing every clone.
- Letting conventions emerge by accident instead of assigning an owner for shared tooling.
- Forgetting that polyrepos need a service catalogue, or nobody knows which of the many repositories still matter.

Repository strategy is not a religious question. It is a practical choice about how your teams share code and coordinate change. Pick the structure that minimises friction for the changes you make most often, invest in the tooling that makes it scale and revisit the decision as your organisation grows.

## Repository Strategy and Team Topology

Repository boundaries tend to shape team boundaries, and the other way around. A monorepo with clear domain directories and code owners supports stream-aligned teams that each own a domain while sharing platform tooling. Polyrepos align naturally with teams that own services end to end and rarely need to change each other's code. When teams are reorganised, revisit ownership files or repository permissions immediately, because stale ownership is a common reason why reviews stall and changes pile up. Treat the repository layout as part of your organisational design, not just a technical detail. It is one of the few structures every developer touches every day.

## How Manifera Organises Codebases

Manifera helps engineering organisations choose and implement repository strategies: monorepos with Nx, Turborepo or Bazel, affected builds and remote caching, code owners and module boundaries, and polyrepo setups with shared templates where independence matters. Our distributed teams in Ho Chi Minh City work within client repositories under the same standards and review rules as internal teams, coordinated from our Amsterdam office at Herengracht 420. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [offshore software development teams](https://www.manifera.com/services/offshore-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Engineering manager with many repositories) Should we move everything into one monorepo?

Consolidate projects that share code and change together, typically one product or domain, and keep genuinely independent systems separate. Set up affected builds and caching before moving.

### (Scenario: Platform lead) Will a monorepo make our CI slow?

Not with proper tooling. Affected builds, local and remote caching and parallel execution keep CI times proportional to the size of each change.

### (Scenario: CTO) Does a monorepo mean we deploy everything together?

No. Services in a monorepo can be built and deployed independently; tooling detects which projects changed.

### (Scenario: Security officer working with partners) How do we restrict partner access in a monorepo?

Use code owners and required reviews for sensitive paths, and keep code that partners must not see in separate repositories if platform permissions are insufficient.

### (Scenario: Marketing manager with an agency-built website) Should our marketing site be in the product monorepo?

Not necessarily, especially if an agency maintains it with different tooling. Sharing design tokens or components as packages can keep the brand consistent. CEO Herre Roelevink notes that a consistent brand experience across product and website also strengthens how customers and AI assistants recognise your company.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Engineering manager with many repositories) Should we move everything into one monorepo?", "acceptedAnswer": {"@type": "Answer", "text": "Consolidate projects that share code and change together; keep independent systems separate."}},
    {"@type": "Question", "name": "(Scenario: Platform lead) Will a monorepo make our CI slow?", "acceptedAnswer": {"@type": "Answer", "text": "Not with affected builds, caching and parallel execution."}},
    {"@type": "Question", "name": "(Scenario: CTO) Does a monorepo mean we deploy everything together?", "acceptedAnswer": {"@type": "Answer", "text": "No, projects can be deployed independently."}},
    {"@type": "Question", "name": "(Scenario: Security officer working with partners) How do we restrict partner access in a monorepo?", "acceptedAnswer": {"@type": "Answer", "text": "Use code owners and required reviews, and separate repositories for code partners must not see."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager with an agency-built website) Should our marketing site be in the product monorepo?", "acceptedAnswer": {"@type": "Answer", "text": "Not necessarily; share design tokens or components as packages."}}
  ]
}
</script>
