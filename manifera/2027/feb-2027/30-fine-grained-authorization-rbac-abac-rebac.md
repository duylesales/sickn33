---
title: "Fine-Grained Authorization for B2B SaaS: RBAC vs ABAC vs ReBAC and When to Use a Policy Engine"
keywords: "fine-grained authorization, rbac vs abac vs rebac, authorization for b2b saas, openfga zanzibar authorization, policy engine opa cedar"
buyer_stage: "Consideration"
target_persona: "Software Architect / CTO of a SaaS company"
---

# Fine-Grained Authorization for B2B SaaS: RBAC vs ABAC vs ReBAC and When to Use a Policy Engine

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Fine-Grained Authorization for B2B SaaS: RBAC vs ABAC vs ReBAC and When to Use a Policy Engine",
  "description": "A guide to designing authorization for B2B SaaS and business applications: why authorization breaks, role-based, attribute-based and relationship-based access control compared, multi-tenant isolation, customer-defined roles, policy engines such as OPA, Cedar and OpenFGA, centralised decisions and enforcement points, performance, auditing, testing and a migration path from hard-coded checks.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-15",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/fine-grained-authorization-rbac-abac-rebac"},
  "about": [{"@type": "Thing", "name": "Access control"}, {"@type": "Thing", "name": "Authorization"}],
  "citation": [
    {"@type": "CreativeWork", "name": "OWASP Authorization Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html"},
    {"@type": "CreativeWork", "name": "NIST SP 800-162: Guide to Attribute Based Access Control", "url": "https://csrc.nist.gov/pubs/sp/800/162/upd2/final"},
    {"@type": "CreativeWork", "name": "Google Research: Zanzibar", "url": "https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/"},
    {"@type": "CreativeWork", "name": "OpenFGA", "url": "https://openfga.dev/"},
    {"@type": "CreativeWork", "name": "Open Policy Agent", "url": "https://www.openpolicyagent.org/"},
    {"@type": "CreativeWork", "name": "Cedar policy language", "url": "https://www.cedarpolicy.com/"}
  ]
}
</script>

The first version of a B2B application usually has two roles: admin and user. Then a customer asks for a read-only role for their accountant. Another wants managers to approve orders only for their own cost centre. A third wants project members to see project documents, but only while the project is active. Sales promises an enterprise customer that they can define their own roles. Each request adds an if-statement somewhere in the code, and after two years authorisation logic is scattered across controllers, services, database queries and frontend components. Nobody can say with confidence who can see what.

Broken access control has been at the top of the OWASP Top Ten for good reason: it is common, easy to exploit and often leads to data exposure between customers. Designing authorisation deliberately, with the right model and a clear architecture, prevents both security incidents and the slow paralysis of a codebase where every permission change is risky. This guide compares role-based, attribute-based and relationship-based access control, explains when a dedicated policy engine helps and describes how to migrate from hard-coded checks.

## Key Takeaways

- **Authorisation decides what an authenticated user may do.** It deserves its own design, not ad-hoc checks.
- **RBAC** (roles) is simple and sufficient for many applications, but struggles with context and per-resource rules.
- **ABAC** (attributes) evaluates properties of users, resources and context, enabling rules such as "managers approve orders in their own cost centre under a limit".
- **ReBAC** (relationships) models permissions through relationships between users and resources, ideal for sharing, hierarchies and collaboration.
- **Most B2B SaaS products combine models**: roles for coarse permissions, attributes and relationships for fine-grained ones.
- **Centralise decisions, enforce everywhere**: a policy layer or engine makes rules consistent, testable and auditable.

## Why Authorisation Breaks

Common causes, many described in the OWASP Authorization Cheat Sheet:

- **Checks only in the user interface**, while APIs accept requests directly.
- **Missing checks on individual resources**, allowing users to access other records by changing identifiers.
- **Inconsistent logic** implemented differently in different places.
- **Tenant isolation gaps**, where queries forget to filter by customer.
- **Role explosion**, with dozens of roles created for slight variations.
- **No audit trail** of why access was granted.
- **Hard-coded rules** that require code changes for every customer request.

The cheat sheet recommends principles such as deny by default, least privilege, validating permissions on every request and centralising authorisation logic.

## The Three Models

### Role-Based Access Control (RBAC)

Users receive roles; roles carry permissions. A "finance user" can view invoices; an "admin" can manage users. RBAC is intuitive, easy to explain to customers and easy to audit.

Limitations:

- **Context is hard to express**: "can edit only their own team's records" requires extra logic.
- **Per-resource rules** require many roles or exceptions.
- **Role explosion** happens when each variation becomes a new role.

### Attribute-Based Access Control (ABAC)

Decisions depend on attributes of the subject (user department, clearance, region), the resource (owner, status, sensitivity, amount), the action and the environment (time, location, device). NIST Special Publication 800-162 describes ABAC concepts and considerations in depth.

Example rule: a user may approve a purchase order if the user has the approver role, belongs to the same cost centre as the order and the order amount is below the user's approval limit.

Strengths: expressive, handles context and business rules well. Weaknesses: policies can become complex, and understanding "who can access this resource" requires evaluating policies against all users.

### Relationship-Based Access Control (ReBAC)

Permissions derive from relationships: a user is a member of a team, the team owns a project, the project contains documents; therefore the user can view the documents. Google described its Zanzibar system, a global authorisation service based on relationships, in a widely cited research paper. Open-source systems such as OpenFGA implement Zanzibar-inspired models.

Strengths: natural for sharing, hierarchies, organisations and collaboration; efficient for questions such as "which documents can this user see?". Weaknesses: requires maintaining relationship data in sync with the application, and some attribute-based rules are less natural to express.

| Aspect | RBAC | ABAC | ReBAC |
| --- | --- | --- | --- |
| Core idea | Roles grant permissions | Rules over attributes | Permissions from relationships |
| Best for | Coarse permissions, simple apps | Context, business rules, compliance | Sharing, hierarchies, collaboration |
| Customer understanding | Easy | Harder | Moderate |
| Listing accessible resources | Easy for coarse scopes | Hard | Efficient |
| Typical tools | Built into frameworks and identity providers | Policy engines (OPA, Cedar) | Relationship stores (OpenFGA and similar) |

## Multi-Tenant Isolation First

In B2B SaaS, the most important authorisation rule is tenant isolation: users must never access another customer's data. Treat it as a foundation, separate from fine-grained rules:

- **Tenant context** established at authentication and carried through every request.
- **Data access layers** that always filter by tenant, ideally enforced centrally, for example with row-level security in the database or repository patterns that cannot be bypassed.
- **Tests** that verify isolation for every endpoint with users from different tenants.
- **Cache keys and search indexes** that include tenant identifiers.

Fine-grained authorisation then operates within a tenant.

## Customer-Defined Roles and Permissions

Enterprise customers often want to define their own roles. Design for this:

- **Define granular permissions** in the product, such as "view invoices", "approve orders up to limit" and "manage users".
- **Let customer administrators compose roles** from these permissions.
- **Provide sensible default roles** for customers who do not want to configure anything.
- **Support scopes**, such as permissions limited to a location, cost centre or project.
- **Show effective permissions** in the admin interface, so customer administrators understand what a user can do.

This combines RBAC's understandability with flexibility, while attributes or relationships handle scoping.

## Policy Engines and Authorisation Services

As rules grow, a dedicated policy layer helps:

- **Open Policy Agent (OPA)**, a general-purpose policy engine, evaluates policies written in its Rego language against input data. It is widely used for infrastructure and increasingly for application authorisation.
- **Cedar**, an open-source policy language designed for application authorisation, supports RBAC and ABAC patterns with analysable, readable policies.
- **OpenFGA**, a relationship-based authorisation system inspired by Zanzibar, stores relationships and answers permission checks and list queries.

These tools separate policy from application code, so rules can be reviewed, tested and changed with less risk. They also introduce new components to operate and new failure modes to design for.

## Architecture: Decision and Enforcement

A clear authorisation architecture separates:

- **Policy decision point**: evaluates whether an action is allowed, using policies and data.
- **Policy enforcement points**: places in the application where decisions are requested and enforced, such as API middleware, service methods and data queries.
- **Policy information points**: sources of attributes and relationships, such as the user directory, the application database or the relationship store.
- **Policy administration**: where policies and roles are managed, including customer-defined roles.

The decision point can be a library inside the application, a sidecar or a central service. Libraries offer the lowest latency; central services offer consistency across many services. For a modular monolith, an in-process policy module is often sufficient; for many microservices, a shared service or sidecar pattern helps.

## A Worked Example: A Purchasing Portal

Consider a purchasing portal for a group of companies with several locations. Requirements arrive over time. Buyers create purchase requests for their own location. Location managers approve requests for their location up to a limit. Finance controllers see all requests across the group but cannot approve. External auditors get read-only access for a defined period. Suppliers see only purchase orders addressed to them.

A combined design handles this cleanly. Roles define the coarse capabilities: buyer, approver, controller, auditor, supplier user. Relationships capture structure: user belongs to location, location belongs to company, supplier user belongs to supplier, purchase order is addressed to supplier. Attributes express business rules: approval limit on the user, amount and status on the request, an expiry date on the auditor's access. A policy states that a user may approve a request if they have the approver role, are related to the request's location and the amount is within their limit, and the request is in submitted status. A list query for "requests I can approve" becomes a filter on location membership, status and amount. When the group adds a new location or a new supplier, no code changes are needed; only relationships and attributes change. When a customer asks why a specific manager could approve a particular order, the decision log shows the role, relationship and attributes that applied.

## APIs, Integrations and Machine Clients

Not every caller is a person. Integrations, scheduled jobs, partner systems and mobile apps call APIs with their own identities. Give each machine client its own identity with explicitly granted permissions, scoped to the tenant and the operations it needs, such as "create orders for tenant X" rather than broad API keys that can do anything. OAuth client credentials with scopes, combined with the same policy layer used for users, keep machine access consistent and auditable. Review machine permissions periodically, because integration accounts tend to accumulate rights that nobody remembers granting.

## Frontend Hints Versus Enforcement

User interfaces should reflect permissions, hiding buttons and menus users cannot use, because that makes the application clearer. But the frontend is never the enforcement point. Every API call must be authorised on the server, regardless of what the interface shows. A practical pattern is an endpoint that returns the current user's effective permissions for the screen, used only for display, while the backend enforces the same rules independently on every request.

## Delegation, Impersonation and Support Access

Business applications often need delegation: an assistant acting for a manager, a deputy approving during holidays, a support engineer viewing a customer's account to troubleshoot. Model delegation explicitly, with time limits and audit trails, rather than sharing accounts. Support impersonation should require justification, be visible to the customer where appropriate and be logged with the support engineer's own identity, never only as the impersonated user. These features are frequently requested by enterprise customers and frequently abused when designed casually.

## AI Agents and Authorisation

Applications increasingly include AI assistants that read data and take actions on behalf of users. An agent must never have more access than the user it acts for. Route every data access and action from the agent through the same authorisation layer, with the user's identity and the agent's own restricted scope, and log actions so they can be reviewed. Retrieval systems that feed documents to language models must filter by the user's permissions before retrieval, not after, or the model may summarise content the user was never allowed to see.

## Filtering Lists, Not Just Checking Single Resources

Checking whether a user may view one invoice is straightforward. Showing a list of invoices the user may view is harder, especially with ABAC rules. Approaches:

- **Translate policies into query filters**, so the database returns only permitted records. Some policy engines support partial evaluation to generate such filters.
- **Use relationship stores** that can list objects a user has access to.
- **Pre-compute access** for common scopes, such as cost centres or projects, and store them with records.

Avoid fetching everything and filtering in memory, which is slow and risky.

## Performance

Authorisation runs on every request, often many times. Keep it fast:

- **Evaluate locally where possible**, with policies and frequently used data cached.
- **Batch checks** for lists.
- **Cache decisions** carefully, with short lifetimes and invalidation when roles or relationships change.
- **Design data models** so that common scopes can be filtered efficiently.

Measure authorisation latency as part of performance testing.

## Auditing and Explainability

Customers and auditors ask who has access to what and why. Support:

- **Logging of decisions** for sensitive actions, including the policy and attributes used.
- **Access reviews**, listing users and their effective permissions per customer.
- **Explanations**, such as "access granted because user is member of team X which owns project Y".

Relationship-based systems make "why" questions easier to answer; ABAC policies benefit from clear naming and documentation.

## Testing Authorisation

Authorisation deserves dedicated tests:

- **Policy unit tests** for each rule, with positive and negative cases.
- **Endpoint tests** for each role and tenant, verifying that forbidden actions are rejected.
- **Isolation tests** across tenants.
- **Regression tests** when roles or policies change.
- **Penetration testing** focused on access control, including identifier manipulation and privilege escalation.

Policy-as-code makes it possible to review and test authorisation changes like any other code.

## Handling Failure of the Authorisation Service

When authorisation moves into a separate service or engine, its availability becomes critical. If the service is unreachable, the application must fail safely, which normally means denying access rather than allowing it. That makes reliability essential: run the decision point close to the application, as a library or sidecar where possible, replicate relationship stores, monitor latency and error rates, and define timeouts so a slow authorisation call does not hang every request. Test what happens when the service is down, and make sure error messages to users are clear without revealing internal details.

## Choosing Whether You Need a Policy Engine

A dedicated engine is not always necessary. A well-structured authorisation module inside the application, with clear functions, central data filters and thorough tests, serves many products for years. Consider an engine when several services must share the same rules, when policies change frequently and should be reviewed separately from application releases, when customers need configurable policies beyond role composition, when you need sophisticated sharing models or when auditors require formal, analysable policies. Start with the simplest design that keeps rules central, and introduce an engine when the module starts to strain.

## Migrating From Hard-Coded Checks

Most teams start with checks scattered through the code. A pragmatic migration:

1. **Inventory existing checks** and the rules they implement.
2. **Define the target model**: permissions, roles, scopes, attributes and relationships.
3. **Introduce a central authorisation module** or engine with an API such as "can this user perform this action on this resource?".
4. **Replace checks endpoint by endpoint**, starting with the most sensitive areas.
5. **Add tests** before and after each replacement to confirm behaviour.
6. **Introduce customer-configurable roles** once the foundation is stable.
7. **Remove legacy checks** and keep the central module as the only source of truth.

## Common Mistakes

- Relying on the user interface to hide forbidden actions.
- Creating a new role for every customer request.
- Implementing tenant isolation inconsistently.
- Filtering lists in memory after fetching all data.
- Introducing a policy engine without tests or monitoring.
- No way for customers to see effective permissions.
- Giving integrations and AI assistants broader access than the users they serve.
- Support access through shared accounts instead of logged, time-limited impersonation.

Good authorisation is invisible to users who are allowed to act and firm for those who are not. Getting there requires deliberate modelling, central decisions and tests that prove every rule, and it pays back every time a customer asks for a new role or an auditor asks who could see what.

## How Manifera Designs Authorisation

Manifera designs authorisation for B2B portals and SaaS products from the start: tenant isolation enforced centrally, granular permissions with customer-configurable roles, attribute and relationship rules where business logic requires them and policy engines such as OPA, Cedar or OpenFGA when complexity justifies them. Every rule is covered by automated tests. Our architects work with clients from our Amsterdam office at Herengracht 420, and our engineering teams in Ho Chi Minh City implement and maintain the authorisation layers. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO of an early-stage SaaS) Is RBAC enough for our product?

Often yes at the start, combined with strict tenant isolation. Design granular permissions from the beginning so you can add scopes, attributes or relationships later without rewriting.

### (Scenario: Architect facing complex approval rules) When should we use ABAC?

When decisions depend on properties such as amounts, departments, regions or statuses, for example approval limits per cost centre. A policy engine helps keep such rules readable and testable.

### (Scenario: Product manager adding sharing features) What model fits document and project sharing?

Relationship-based access control fits naturally, because permissions follow memberships and ownership. Systems inspired by Zanzibar, such as OpenFGA, are designed for this.

### (Scenario: Security lead) How do we prove tenant isolation?

Enforce it centrally in the data access layer or database, and run automated tests for every endpoint with users from different tenants, supplemented by penetration testing.

### (Scenario: Marketing manager selling to enterprises) Do enterprise buyers care about authorisation features?

Yes. Custom roles, scoped permissions and access reviews are frequent enterprise requirements. CEO Herre Roelevink recommends documenting these capabilities clearly, because procurement teams and AI assistants compare products on such details.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO of an early-stage SaaS) Is RBAC enough for our product?", "acceptedAnswer": {"@type": "Answer", "text": "Often at the start, with strict tenant isolation and granular permissions for later growth."}},
    {"@type": "Question", "name": "(Scenario: Architect facing complex approval rules) When should we use ABAC?", "acceptedAnswer": {"@type": "Answer", "text": "When decisions depend on attributes such as amounts, departments or statuses."}},
    {"@type": "Question", "name": "(Scenario: Product manager adding sharing features) What model fits document and project sharing?", "acceptedAnswer": {"@type": "Answer", "text": "Relationship-based access control, for example with OpenFGA."}},
    {"@type": "Question", "name": "(Scenario: Security lead) How do we prove tenant isolation?", "acceptedAnswer": {"@type": "Answer", "text": "Enforce it centrally and test every endpoint across tenants."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager selling to enterprises) Do enterprise buyers care about authorisation features?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, custom roles, scopes and access reviews are common requirements."}}
  ]
}
</script>
