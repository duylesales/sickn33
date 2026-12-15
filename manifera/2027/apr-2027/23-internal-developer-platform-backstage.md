---
title: "Internal Developer Platform: How Platform Engineering and Backstage Reduce Developer Friction"
keywords: "internal developer platform, platform engineering, backstage developer portal, golden paths, software catalog"
buyer_stage: "Consideration"
target_persona: "CTO / VP Engineering of a Growing Software Organisation With Multiple Product Teams"
---

# Internal Developer Platform: How Platform Engineering and Backstage Reduce Developer Friction

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Internal Developer Platform: How Platform Engineering and Backstage Reduce Developer Friction",
  "description": "A practical guide to internal developer platforms and platform engineering: why cognitive load on product teams grows, what the CNCF platforms white paper says about platform value and attributes, platform as a product, self-service, golden paths, Backstage with its software catalog, software templates and TechDocs, building a minimum viable platform, measuring success, team setup, pitfalls and when a platform is premature.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-12",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/internal-developer-platform-backstage"},
  "about": [{"@type": "Thing", "name": "Internal developer platform"}, {"@type": "Thing", "name": "Platform engineering"}, {"@type": "Thing", "name": "Backstage"}],
  "citation": [
    {"@type": "CreativeWork", "name": "CNCF Platforms White Paper", "url": "https://tag-app-delivery.cncf.io/whitepapers/platforms/"},
    {"@type": "CreativeWork", "name": "What is Backstage?", "url": "https://backstage.io/docs/overview/what-is-backstage"}
  ]
}
</script>

A Dutch scale-up in online insurance has grown from two to twelve product teams in three years. Each team sets up its own pipelines, Kubernetes manifests, monitoring dashboards and secrets handling. New services take two to three weeks before they can be deployed. Nobody has a complete overview of which services exist, who owns them and which libraries they use. When a vulnerability is announced in a common library, it takes days to find every affected service. Developers complain they spend more time on infrastructure than on insurance products. The VP Engineering is considering an internal developer platform.

Platform engineering has become one of the most discussed topics in software organisations. Done well, it removes friction and gives product teams more time for their product. Done badly, it creates an internal bureaucracy that teams work around. This guide explains what an internal developer platform is, what the CNCF recommends, how Backstage fits and how to start.

## Key Takeaways

- **Product teams carry more and more infrastructure responsibility**, which the CNCF platforms white paper identifies as a growing drain on their time and cognitive energy.
- **An internal developer platform curates foundational capabilities** such as deployment, databases, observability and security, and offers them through self-service.
- **Treat the platform as a product**: designed around its users, with documentation, onboarding and a focus on user experience.
- **Golden paths**, templates plus documentation for common tasks, are among the most valuable platform features.
- **Backstage is an open source framework for building developer portals**, with a software catalog, software templates and TechDocs. It is a portal, not the whole platform.
- **Start small**: a minimum viable platform solving the biggest pain points beats a grand design.
- **Measure success** by developer satisfaction, delivery speed and organisational efficiency, not by features shipped.

## Why Platforms Are Needed

The CNCF platforms white paper describes how process improvements have given product teams flexible infrastructure and developer services, but have also gradually shifted more responsibility for supporting services to product teams. Those teams spend more time and cognitive energy on infrastructure concerns and less on producing value.

According to the white paper, by investing in platforms enterprises can:

- Reduce cognitive load on product teams and accelerate delivery.
- Improve reliability and resilience by dedicating experts to configure and manage capabilities.
- Accelerate delivery by reusing and sharing tools and knowledge across teams.
- Reduce security, regulatory and functional risks by governing platform capabilities.
- Use cloud and managed services cost-effectively while keeping control over the user experience.

The paper notes that these benefits arise because a few platform teams serve many product teams, consolidate common functionality and emphasise user experience.

## What an Internal Developer Platform Is

The white paper describes platforms as curating and presenting foundational capabilities, frameworks and experiences to facilitate and accelerate the work of internal customers such as developers and data scientists. In practice, an internal developer platform combines:

| Layer | Examples |
|---|---|
| Interfaces | Developer portal, command-line tools, APIs, IDE integrations |
| Golden paths | Templates for new services, standard pipelines, documentation |
| Capabilities | Deployment, environments, databases, messaging, secrets, observability |
| Governance | Security defaults, policies, compliance checks, cost controls |
| Infrastructure | Kubernetes, cloud services, networking, identity |

The platform is the combination of these, offered consistently and with self-service.

## Attributes of a Good Platform

The CNCF white paper lists attributes of successful platforms:

- **Platform as a product**: designed and evolved based on user requirements, prioritising capabilities that serve most teams.
- **User experience**: consistent interfaces that meet users where they are, through GUIs, APIs, command-line tools, IDEs and portals.
- **Documentation and onboarding**: proper documentation and tools to onboard new projects quickly; the paper describes a template plus documentation as a golden path.
- **Self-service**: users request and receive capabilities autonomously and automatically, for example requesting a database and receiving its location and credentials via a tool or form.
- **Reduced cognitive load**: implementation details hidden; users should not have to operate the services the platform offers.
- **Optional and composable**: teams can use parts of the platform and provision their own capabilities when the platform does not offer what they need.
- **Secure by default**: compliance and validation built in based on organisational rules.

The "optional and composable" attribute deserves emphasis: a platform that forces teams into a single way of working for everything generates resistance and shadow infrastructure.

## Golden Paths

Golden paths are opinionated, well-supported ways to do common things: create a new service, add a database, set up monitoring, deploy to production. The white paper gives the example of a reusable workflow for building, scanning, testing, deploying and observing a web application on Kubernetes, offered with a project template and documentation.

A good golden path:

- Produces a working, deployable service in minutes, with pipeline, monitoring and security defaults.
- Encodes organisational standards so teams do not have to research them.
- Is maintained by the platform team and updated as standards evolve.
- Remains a path, not a cage: teams can deviate when they have good reasons.

## Backstage: A Framework for Developer Portals

Backstage describes itself as an open source framework for building developer portals, powered by a centralised software catalog. It aims to restore order to microservices and infrastructure while letting product teams ship quickly without compromising autonomy. Out of the box, Backstage includes:

- **Software Catalog**: for managing all software, such as microservices, libraries, data pipelines, websites and ML models, with ownership and metadata.
- **Software Templates**: for quickly creating new projects with the organisation's best practices built in, the technical form of golden paths.
- **TechDocs**: for creating, maintaining and finding technical documentation with a docs-like-code approach.
- **Plugins**: an ecosystem of open source plugins that extend functionality.

Backstage was created at Spotify and is a CNCF incubation project.

## A Portal Is Not a Platform

A common mistake is equating Backstage with the platform. Backstage is a portal: the front door through which developers discover services, create projects and access documentation and tools. The actual capabilities, such as pipelines, environments, databases and observability, must exist behind it. Installing Backstage without investing in those capabilities gives developers a nice catalogue of the same old friction.

Conversely, a platform does not need a portal on day one. Command-line tools and good templates can deliver value before a portal exists.

## The Software Catalog: Underrated Value

The software catalog alone often justifies the effort. Knowing which services exist, who owns them, which systems they belong to, which APIs they expose and which dependencies they have helps with:

- Incident response: finding the owner of a failing service quickly.
- Security: identifying all services affected by a vulnerable library.
- Onboarding: understanding the landscape as a new developer.
- Governance: tracking which services meet standards.

Keeping the catalog accurate requires automation: metadata files in each repository, validation in pipelines and regular clean-up.

## Building a Minimum Viable Platform

Start with the biggest pain points, identified by talking to product teams:

1. **Interview teams** about where they lose time: setting up services, deployments, environments, secrets, monitoring.
2. **Pick one or two journeys** with the highest pain, often "create a new service and deploy it to production".
3. **Build a golden path** for that journey: template, pipeline, deployment configuration, monitoring and documentation.
4. **Pilot with one or two teams** and iterate based on feedback.
5. **Add a catalog** to give visibility of services and owners.
6. **Expand** to the next journeys, such as provisioning databases or creating preview environments.

This approach delivers visible value within months and builds trust.

## The Platform Team

The white paper describes platform teams as responsible for the interfaces and experiences of platform capabilities, such as web portals, APIs and golden path templates, working with infrastructure teams on one side and product teams on the other to gather feedback. Practical points:

- Staff the team with engineers who understand both infrastructure and development.
- Include product management skills: user research, roadmaps and communication.
- Treat product teams as customers: support channels, office hours, release notes.
- Avoid becoming a ticket-driven operations team; invest in self-service instead.

## Measuring Success

The CNCF white paper discusses measuring platforms by user satisfaction and productivity, organisational efficiency and product and feature delivery. Concrete indicators:

| Area | Example indicators |
|---|---|
| Developer experience | Satisfaction surveys, time spent on infrastructure tasks |
| Speed | Time to create and deploy a new service, lead time for changes |
| Adoption | Share of services using golden paths, active portal users |
| Reliability | Deployment failure rates, time to restore service |
| Governance | Share of services meeting security and compliance standards |
| Efficiency | Reduction in duplicated tooling and infrastructure cost |

Measure a baseline before starting, so improvements can be shown.

## Security and Compliance by Default

Platforms are an effective way to embed security: templates with secure defaults, pipelines with dependency and container scanning, standard secrets management, policy checks on infrastructure configuration and consistent logging. The white paper calls this "secure by default". For regulated companies, this makes compliance evidence easier to collect, because services built on the platform share the same controls.

## Self-Service Infrastructure in Practice

Self-service is where platforms earn their reputation. The CNCF white paper's example is a developer requesting a database and receiving its location and credentials through a command-line tool or a portal form. Behind such a request, the platform typically:

- Validates the request against policies, such as allowed sizes, regions and data classifications.
- Provisions the resource through infrastructure as code, using the organisation's approved modules.
- Registers the resource in the software catalog with its owner.
- Stores credentials in the secrets manager and makes them available to the service.
- Sets up backups, monitoring and alerts by default.

Each of these steps used to be a ticket or a manual task. Automating the most frequent requests, such as databases, message queues, storage buckets and preview environments, often saves more time than any other platform investment.

## Documentation as a Platform Capability

Developers lose a surprising amount of time searching for information: how to request access, which library to use, how a service works. Backstage's TechDocs follows a docs-like-code approach, keeping documentation in the same repository as the code and publishing it in the portal. This makes documentation part of the normal development workflow and review process. Platform teams should lead by example with excellent documentation of platform capabilities, and templates should include a documentation skeleton so every new service starts with a readme, runbook and architecture notes.

## Funding and Governance of the Platform

A platform is a long-term internal product and needs stable funding, not project budgets that end after the first release. Agree on how the platform team is funded, how priorities are set, for example through a platform roadmap reviewed with product team representatives, and how decisions about standards are made. A lightweight governance forum where platform and product teams meet regularly keeps the platform aligned with real needs and prevents both neglect and overreach.

## When a Platform Is Premature

Platform engineering is not for every organisation. With one or two teams, a few shared scripts and documented conventions may be enough. A dedicated platform team makes sense when several teams repeatedly solve the same infrastructure problems, onboarding is slow, standards diverge and governance becomes hard. Starting too early creates overhead; starting too late means untangling many divergent setups.

## Pitfalls

- **Building in isolation**: designing the platform without product team input.
- **Mandating instead of attracting**: forcing adoption rather than making the platform the easiest option.
- **Portal first, capabilities later**: a portal without real self-service.
- **Trying to cover everything**: spreading the team thin instead of excelling at the most common journeys.
- **Neglecting maintenance**: templates that go stale and lead teams astray.
- **Ignoring costs**: running a platform requires sustained investment.

## Migrating Existing Services

New services benefit immediately from golden paths, but existing services hold most of the value and risk. Migrate them gradually: register them in the catalog first, then align pipelines with platform standards, then move deployment and observability to platform capabilities when teams touch the services anyway. Offer migration support, such as pairing sessions or migration scripts, and track progress. Forcing all services to migrate at once disrupts product work and breeds resentment.

## A Worked Example: Twelve Teams, One Path

Return to the insurance scale-up. Interviews show that creating and deploying a new service and finding service owners are the biggest pains. A small platform team builds a golden path: a Backstage software template creates a repository with a service skeleton, pipeline, container build, Kubernetes deployment, monitoring dashboards and secrets integration, with documentation in TechDocs. Two teams pilot it and suggest improvements. The software catalog is populated from metadata files in each repository, validated in pipelines. Within six months, a new service goes from idea to production in a day instead of weeks, most services are registered with owners, and the next library vulnerability is traced to affected services in minutes.

## Common Mistakes

- Equating a developer portal with a platform.
- Building without talking to product teams.
- Forcing every team onto every platform capability.
- Letting golden path templates go stale.
- Measuring outputs, such as features built, instead of outcomes for developers.
- Starting a platform team too early or too late.
- Underinvesting in documentation and onboarding.

## How Manifera Supports Platform Engineering

Manifera helps software organisations improve developer productivity: platform roadmaps based on team interviews, golden path templates, CI/CD pipelines, Kubernetes deployment standards, Backstage implementations with software catalogs and TechDocs, and secure-by-default configurations. Our engineers in Ho Chi Minh City build and maintain these platforms, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: VP Engineering) When do we need an internal developer platform?

When several teams repeatedly solve the same infrastructure problems, onboarding is slow and standards diverge. With one or two teams, conventions may be enough.

### (Scenario: Platform engineer) Is Backstage our platform?

No. Backstage is a framework for building a developer portal; the capabilities behind it, such as pipelines and environments, make up the platform.

### (Scenario: Developer) Will the platform restrict how we work?

A good platform is optional and composable: it makes the common path easy while allowing justified deviations.

### (Scenario: CTO) How do we measure whether it works?

Track developer satisfaction, time to deliver new services, adoption of golden paths, reliability and governance indicators against a baseline.

### (Scenario: Security officer) How does a platform help security?

Golden paths and templates embed secure defaults, scanning and policies, so every service starts compliant.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: VP Engineering) When do we need an internal developer platform?", "acceptedAnswer": {"@type": "Answer", "text": "When multiple teams repeat the same infrastructure work and standards diverge."}},
    {"@type": "Question", "name": "(Scenario: Platform engineer) Is Backstage our platform?", "acceptedAnswer": {"@type": "Answer", "text": "No; it is a portal framework on top of platform capabilities."}},
    {"@type": "Question", "name": "(Scenario: Developer) Will the platform restrict how we work?", "acceptedAnswer": {"@type": "Answer", "text": "A good platform is optional and composable."}},
    {"@type": "Question", "name": "(Scenario: CTO) How do we measure whether it works?", "acceptedAnswer": {"@type": "Answer", "text": "Developer satisfaction, delivery speed, adoption and governance against a baseline."}},
    {"@type": "Question", "name": "(Scenario: Security officer) How does a platform help security?", "acceptedAnswer": {"@type": "Answer", "text": "Templates embed secure defaults and policies."}}
  ]
}
</script>
