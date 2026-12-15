---
title: "API-First Development With OpenAPI: Designing the Contract Before Writing Code"
keywords: "api-first development, openapi specification, api design first, api contract, nlgov rest api design rules"
buyer_stage: "Consideration"
target_persona: "CTO / Product Owner of an Organisation Building APIs for Apps, Partners or Government Data Exchange"
---

# API-First Development With OpenAPI: Designing the Contract Before Writing Code

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "API-First Development With OpenAPI: Designing the Contract Before Writing Code",
  "description": "A practical guide to API-first development with the OpenAPI Specification: what API-first means, benefits such as parallel development and reuse, the role of OpenAPI as a language-agnostic contract, the API-first lifecycle, design reviews and style guides, the NLGov REST API Design Rules for the Dutch public sector, mocking, code generation, contract validation, versioning, documentation and developer experience, governance and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-16",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/api-first-development-openapi"},
  "about": [{"@type": "Thing", "name": "API-first development"}, {"@type": "Thing", "name": "OpenAPI Specification"}, {"@type": "Thing", "name": "API design"}],
  "citation": [
    {"@type": "CreativeWork", "name": "What is OpenAPI?", "url": "https://www.openapis.org/what-is-openapi"},
    {"@type": "CreativeWork", "name": "OpenAPI Specification (latest)", "url": "https://spec.openapis.org/oas/latest.html"},
    {"@type": "CreativeWork", "name": "Swagger: Understanding the API-First Approach to Building Products", "url": "https://swagger.io/resources/articles/adopting-an-api-first-approach/"},
    {"@type": "CreativeWork", "name": "Forum Standaardisatie: REST-API Design Rules", "url": "https://www.forumstandaardisatie.nl/open-standaarden/rest-api-design-rules"}
  ]
}
</script>

A Dutch provider of software for housing associations is building a new tenant portal, a mobile app and integrations with municipalities and contractors. In previous projects, the backend team built endpoints first and the frontend and mobile teams waited, then discovered that responses did not contain what screens needed. Partners received APIs with inconsistent naming and documentation written after the fact. Municipalities now ask whether the APIs follow Dutch government API standards. The CTO wants to change the way of working: design the API contract first, agree on it and then build in parallel.

That is the essence of API-first development. With the OpenAPI Specification as the contract language, teams can review designs before writing code, generate mocks and documentation and validate implementations against the agreed contract. This guide explains how to apply API-first in practice.

## Key Takeaways

- **API-first treats APIs as first-class products**, designed deliberately before implementation, as Swagger's introduction to the approach describes.
- **A contract written in an API description language** is the foundation; OpenAPI is the most widely used for HTTP APIs.
- **OpenAPI is programming-language agnostic**, written in YAML or JSON, and supports the whole API lifecycle, according to the OpenAPI Initiative.
- **Benefits include parallel development, reuse, faster delivery and better developer experience**.
- **Design reviews and style guides** make APIs consistent across teams.
- **For the Dutch public sector, the NLGov REST API Design Rules are on the "apply or explain" list** and must be applied to REST APIs that expose government information or functionality.
- **Contracts must be enforced**: validate implementations against the specification in CI, or the contract drifts from reality.

## What API-First Means

Swagger's article on the approach explains that API-first means treating APIs as first-class citizens: everything about a project revolves around the idea that the product will be consumed by client applications and devices. It involves developing consistent, reusable APIs by using an API description language to establish a contract for how the API should behave, spending more time on design and collaborating with stakeholders on feedback before any code is written.

The contrast is with code-first development, where the API emerges from implementation and documentation is generated or written afterwards. Code-first can be faster for a single team building a single client, but it tends to produce APIs shaped by internal models rather than consumer needs.

## The Benefits

Swagger's article lists several benefits of API-first:

| Benefit | How it works |
|---|---|
| Parallel development | Teams work against the agreed contract and mock APIs instead of waiting for implementations |
| Lower cost | APIs and code are reused across projects; many problems are solved during design |
| Faster time to market | Tools generate documentation, SDKs and mock servers from the definition |
| Better developer experience | Well-designed, documented, consistent APIs are easier to adopt |
| Reduced risk of failure | APIs are reliable, consistent and easy to use because they are designed deliberately |

For the housing software provider, parallel development alone would remove weeks of waiting per project.

## The OpenAPI Specification

The OpenAPI Initiative describes the OpenAPI Specification (OAS) as a consistent means to carry information through each stage of the API lifecycle: a specification language for HTTP APIs that defines structure and syntax independently of the programming language. Specifications are written in YAML or JSON for easy sharing. With OAS, you can quickly discover how an API works, configure infrastructure, generate client code and create test cases. The latest published version at the time of writing is OpenAPI Specification v3.2.1.

An OpenAPI document typically describes:

- Paths and operations, such as GET /tenants/{id}.
- Parameters, request bodies and responses with status codes.
- Schemas for data structures, with types, formats and constraints.
- Security schemes, such as OAuth 2.0.
- Examples, descriptions and metadata for documentation.

## The API-First Lifecycle

The OpenAPI Initiative explains that OAS is not a point-in-time activity but fundamental to the API lifecycle, from design through deployment and support, and it describes a lifecycle based on API-first design, where the interface is designed without writing implementation code.

A practical lifecycle:

1. **Understand consumers**: which screens, partners or processes will use the API and what they need.
2. **Design the contract** in OpenAPI, guided by a style guide.
3. **Review** with consumers, architects and security.
4. **Mock** the API from the specification so consumers can start building.
5. **Implement** the provider against the contract.
6. **Validate** the implementation against the specification in CI.
7. **Publish** documentation and SDKs generated from the specification.
8. **Evolve** the API through versioned changes to the contract.

## Design Reviews and Style Guides

Consistency across APIs comes from shared rules: naming conventions, resource structure, pagination, filtering, error formats, date and currency formats, versioning and security. Write them down in a style guide and check them automatically with linters on OpenAPI documents in pull requests. Human design reviews focus on what linters cannot judge: whether the API fits consumers' needs and the business domain.

## The NLGov REST API Design Rules

For organisations working with the Dutch public sector, there is an established style guide. Forum Standaardisatie lists the NLGov REST API Design Rules as a mandatory standard on the "apply or explain" list. They are a set of agreements developers follow when building REST APIs for the public sector, making APIs predictable and data exchange between organisations easier. The standard must be applied when offering REST APIs that expose government information or functionality, and applies to Dutch government bodies, including central government, provinces, municipalities and water authorities, and to institutions in the (semi-)public sector.

For the housing software provider, whose APIs exchange data with municipalities, aligning with these rules makes integration smoother and answers the municipalities' question directly. Private sector companies can also adopt them as a well-considered style guide.

## Designing Around Consumer Needs

The most common design flaw is an API that mirrors the internal data model: one endpoint per database table, internal codes exposed as-is and responses containing everything or too little. Consumer-centred design starts from the tasks consumers perform. For the tenant portal, that means questions such as "show my open repair requests with their status and appointment" rather than "list rows of the requests table". Practical techniques:

- Write example requests and responses for real screens and partner processes before defining schemas.
- Use domain language that consumers understand, not internal abbreviations.
- Design resources around business concepts, such as repair requests, contracts and payments.
- Decide pagination, filtering and sorting based on how consumers will search.

Reviewing these examples with consumers catches most design problems before they become expensive.

## Consistent Error Handling

Errors are part of the contract. Consumers need to know which errors can occur, what they mean and how to react. Define a consistent error format for all APIs, with a machine-readable code, a human-readable message and details for validation errors per field. Document error responses for every operation in the OpenAPI specification, including authentication failures, validation errors, conflicts and rate limiting. Mock servers should be able to return these errors, so consumer teams build proper error handling from the start rather than discovering error cases in production.

## A Design Review Checklist

| Question | Why it matters |
|---|---|
| Does every operation serve a known consumer need? | Avoids speculative endpoints that must be maintained forever |
| Are names consistent with the style guide and domain language? | Predictability for developers |
| Are pagination, filtering and sorting defined consistently? | Performance and usability |
| Are error responses documented for each operation? | Robust consumer behaviour |
| Are security schemes and scopes defined per operation? | Authorisation by design |
| Are sensitive fields identified and minimised? | Privacy and data protection |
| Are changes backward compatible, or versioned? | Protects existing consumers |
| Are realistic examples included? | Better mocks and documentation |

## Workflows Across Multiple Calls

Some consumer tasks require several API calls in sequence, such as creating a repair request, uploading photos and scheduling an appointment. Documenting these workflows helps integrators understand the intended order and dependencies. The OpenAPI Initiative also publishes Arazzo, a specification for describing sequences of API calls, alongside OpenAPI. Even without dedicated tooling, documenting key workflows with examples in the developer portal greatly reduces integration questions.

## Mocking and Parallel Development

With an agreed specification, mock servers return example responses defined in the contract. Frontend and mobile teams build screens against the mock; partner developers explore the API before it exists. When the real implementation arrives, switching is a configuration change. Keep examples in the specification realistic, including error responses, so consumers handle failures from the start.

## Code Generation

OpenAPI tooling can generate server stubs, client SDKs and data models. Used well, generation removes boilerplate and keeps clients aligned with the contract. Practical advice:

- Generate client SDKs for consumers, especially partners, to reduce integration effort.
- Generate server interfaces or models, but keep business logic in hand-written code.
- Regenerate as part of the build so generated code never drifts.
- Review generated code once to ensure it meets your quality and security standards.

## Enforcing the Contract

The biggest risk of API-first is a specification that slowly diverges from the implementation. Prevent this by:

- Validating requests and responses against the specification in automated tests.
- Running contract checks in CI on every change to provider or specification.
- Detecting breaking changes between specification versions automatically before merge.
- Treating the specification as code: reviewed, versioned and owned.

Consumer-driven contract tests complement this by showing which parts of the API consumers actually depend on.

## Versioning and Evolution

APIs change. Good practices:

- Prefer additive, backward-compatible changes: new optional fields and new endpoints.
- Avoid changing the meaning of existing fields.
- Introduce a new major version only for unavoidable breaking changes, and run old and new versions in parallel with a deprecation period.
- Communicate deprecations through documentation, headers and direct contact with partners.
- Keep a changelog generated from specification diffs.

The NLGov REST API Design Rules include rules on versioning for public sector APIs, which provide a useful reference.

## Documentation and Developer Experience

Swagger's article notes that API consumers are most often developers and that developer experience can make or break an API. Documentation generated from the specification is always up to date, but needs more than reference pages: getting-started guides, authentication instructions, examples for common tasks, sandbox access and clear error explanations. Measure developer experience by time to first successful call and by support questions from integrators.

## Security by Design

Designing the contract first is the right moment to design security: authentication schemes, scopes per operation, which fields are sensitive, rate limits and input constraints such as maximum lengths and formats. Explicit schemas with constraints allow automated validation that rejects malformed input before it reaches business logic. Review designs against common API security risks, such as broken object-level authorisation, before implementation.

## Governance at Scale

With many teams and APIs, light governance keeps the landscape coherent:

- An API catalogue listing all APIs, owners, versions and consumers.
- A style guide with automated linting.
- Design reviews for new APIs and breaking changes.
- Shared components in specifications, such as error formats and pagination.
- Metrics on usage, errors and adoption per API.

Avoid heavy approval boards that slow every change; automate what can be automated and focus human review on design quality.

## When Code-First Is Fine

API-first adds upfront effort. For an internal API used by one frontend built by the same team, with no partners or reuse, code-first with generated documentation may be pragmatic. Switch to API-first as soon as multiple consumers, external partners, parallel teams or public sector standards are involved.

## A Worked Example: Tenant Portal and Municipal Integrations

Return to the housing software provider. For the tenant portal, the team first maps the screens and partner processes, then designs the OpenAPI specification following the NLGov REST API Design Rules, with linting in pull requests. A design review with frontend, mobile and integration developers adjusts several resources before any code is written. Mock servers let the portal and app teams start immediately, while the backend implements the contract. Contract validation runs in CI, and breaking change detection blocks unintended changes. Documentation and a client SDK are generated for contractors. Municipalities receive APIs that follow familiar rules, and the portal launches without the usual weeks of integration rework.

## Common Mistakes

- Writing the specification after the implementation and calling it API-first.
- Designing APIs around database tables instead of consumer needs.
- Letting the specification drift because it is not validated in CI.
- Skipping design reviews with actual consumers.
- Introducing breaking changes without versioning and deprecation.
- Ignoring public sector API standards when working with government bodies.
- Generating code but putting business logic in generated files.

## How Manifera Designs and Builds APIs

Manifera designs and builds APIs for portals, mobile apps, partners and government data exchange: API-first design with OpenAPI, style guides and linting, alignment with the NLGov REST API Design Rules, mock servers, code generation, contract validation and developer documentation. Our engineers in Ho Chi Minh City build these APIs, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [web application development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO) What is the main benefit of API-first?

Teams agree on the contract early and work in parallel against mocks, avoiding waiting and late integration rework.

### (Scenario: Developer) Does API-first mean writing YAML by hand?

Often, with editors and linters to help. Some teams design visually, but the result is an OpenAPI document that is reviewed and versioned.

### (Scenario: Product owner) Do we have to follow the NLGov REST API Design Rules?

Dutch government bodies and (semi-)public institutions must apply them for REST APIs exposing government information; others can adopt them voluntarily.

### (Scenario: Architect) How do we keep the specification and implementation in sync?

Validate requests and responses against the specification in CI and detect breaking changes automatically.

### (Scenario: Integration partner) Will we get SDKs and documentation?

With API-first, documentation and client SDKs can be generated from the specification and kept up to date.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO) What is the main benefit of API-first?", "acceptedAnswer": {"@type": "Answer", "text": "Early agreement and parallel development."}},
    {"@type": "Question", "name": "(Scenario: Developer) Does API-first mean writing YAML by hand?", "acceptedAnswer": {"@type": "Answer", "text": "Often, with editors and linters; the result is a reviewed OpenAPI document."}},
    {"@type": "Question", "name": "(Scenario: Product owner) Do we have to follow the NLGov REST API Design Rules?", "acceptedAnswer": {"@type": "Answer", "text": "Mandatory for Dutch public bodies exposing government data; voluntary for others."}},
    {"@type": "Question", "name": "(Scenario: Architect) How do we keep the specification and implementation in sync?", "acceptedAnswer": {"@type": "Answer", "text": "Validate against the spec in CI and detect breaking changes."}},
    {"@type": "Question", "name": "(Scenario: Integration partner) Will we get SDKs and documentation?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, generated from the specification."}}
  ]
}
</script>
