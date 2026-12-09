---
title: "Enterprise SSO with SAML, OIDC and SCIM: Making Your SaaS Ready for Large Customers"
keywords: "enterprise sso, saml sso integration, scim user provisioning, openid connect saas, enterprise readiness saas"
buyer_stage: "Decision"
target_persona: "SaaS Founder / CTO / Head of Product"
---

# Enterprise SSO with SAML, OIDC and SCIM: Making Your SaaS Ready for Large Customers

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Enterprise SSO with SAML, OIDC and SCIM: Making Your SaaS Ready for Large Customers",
  "description": "A practical guide to enterprise single sign-on and user provisioning for SaaS products: why enterprise customers require SSO, SAML 2.0 versus OpenID Connect, SCIM provisioning and deprovisioning, multi-tenant identity architecture, just-in-time provisioning, role and group mapping, security pitfalls in SAML, build versus buy, testing with Microsoft Entra ID, Okta and others, onboarding and support, pricing, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-25",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/saml-scim-enterprise-sso"},
  "about": [{"@type": "Thing", "name": "Single sign-on"}, {"@type": "Thing", "name": "SAML"}, {"@type": "Thing", "name": "SCIM"}],
  "citation": [
    {"@type": "CreativeWork", "name": "OASIS: Security Assertion Markup Language (SAML)", "url": "https://www.oasis-open.org/standard/saml/"},
    {"@type": "CreativeWork", "name": "OASIS: SAML 2.0 core specification", "url": "https://docs.oasis-open.org/security/saml/v2.0/saml-core-2.0-os.pdf"},
    {"@type": "CreativeWork", "name": "OpenID Connect Core 1.0", "url": "https://openid.net/specs/openid-connect-core-1_0.html"},
    {"@type": "CreativeWork", "name": "RFC 7644: SCIM Protocol", "url": "https://www.rfc-editor.org/rfc/rfc7644"},
    {"@type": "CreativeWork", "name": "RFC 7643: SCIM Core Schema", "url": "https://www.rfc-editor.org/rfc/rfc7643"},
    {"@type": "CreativeWork", "name": "Microsoft: Tutorial: Develop and plan provisioning for a SCIM endpoint", "url": "https://learn.microsoft.com/en-us/entra/identity/app-provisioning/use-scim-to-provision-users-and-groups"},
    {"@type": "CreativeWork", "name": "Microsoft: What is single sign-on in Microsoft Entra ID", "url": "https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/what-is-single-sign-on"},
    {"@type": "CreativeWork", "name": "Okta Developer: Understanding SCIM", "url": "https://developer.okta.com/docs/concepts/scim/"},
    {"@type": "CreativeWork", "name": "OWASP SAML Security Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/SAML_Security_Cheat_Sheet.html"},
    {"@type": "CreativeWork", "name": "Keycloak", "url": "https://www.keycloak.org/"},
    {"@type": "CreativeWork", "name": "GDPR Article 32: Security of processing", "url": "https://gdpr-info.eu/art-32-gdpr/"}
  ]
}
</script>

A Dutch SaaS company sells a project management platform for engineering firms. Small customers sign up with email and password and are happy. Then the company reaches the final stage of a deal with a large construction group with four thousand employees. The customer's IT security team sends a questionnaire: Do you support SAML single sign-on with our Microsoft Entra ID? Do you support SCIM provisioning so that leavers lose access automatically? Can we map our security groups to roles in your application? Can we enforce multi-factor authentication through our own policies? The answer to all four questions is no, and the deal stalls.

For B2B SaaS companies, enterprise single sign-on and provisioning are often the gate between small customers and large ones. This guide explains what enterprise customers expect, how SAML, OpenID Connect and SCIM work, how to design a multi-tenant identity architecture and whether to build these capabilities yourself or use an identity platform.

## Key Takeaways

- **Enterprise customers expect users to log in with their own identity provider**, such as Microsoft Entra ID, Okta or Google Workspace, through SSO.
- **SAML 2.0 is still widely required**, while OpenID Connect is the modern standard; supporting both covers most customers.
- **SCIM automates user provisioning and deprovisioning**, ensuring leavers lose access immediately.
- **Multi-tenant identity architecture** must route each user to the right identity provider and map groups to roles per customer.
- **SAML implementations have well-known security pitfalls**; use mature libraries or identity platforms rather than writing XML signature validation yourself.
- **Self-service configuration and good documentation** reduce onboarding effort for each enterprise customer.
- **Build versus buy** depends on your scale, team and requirements; identity platforms and open-source servers save significant effort.

## Why Enterprise Customers Require SSO

For a large organisation, every application with its own passwords is a risk and a cost. Users reuse weak passwords, helpdesks reset them and, most importantly, when employees leave, their accounts in dozens of SaaS products may stay active. Single sign-on centralises authentication in the organisation's identity provider, where security policies such as multi-factor authentication, conditional access based on device or location and session limits are enforced consistently. Microsoft's documentation on single sign-on in Entra ID describes how enterprise applications are connected for this purpose.

For the SaaS vendor, supporting enterprise SSO is therefore not only a feature but part of passing security reviews, meeting compliance requirements and shortening sales cycles.

## SAML 2.0 and OpenID Connect

Two standards dominate enterprise SSO.

| Aspect | SAML 2.0 | OpenID Connect (OIDC) |
| --- | --- | --- |
| Standardised by | OASIS | OpenID Foundation, built on OAuth 2.0 |
| Format | XML assertions, digitally signed | JSON Web Tokens |
| Typical flows | Browser redirects and POSTs between service provider and identity provider | Authorisation code flow with redirects and token exchange |
| Strengths | Universally supported by enterprise identity providers, mature | Modern, simpler to implement correctly, suitable for mobile and APIs |
| Weaknesses | Complex XML signatures, security pitfalls, less suited to mobile | Some older enterprise setups prefer SAML |
| Typical use | Enterprise SSO for web applications | Modern web, mobile and API authentication, also enterprise SSO |

The OASIS SAML specifications define assertions, protocols and bindings. In a typical SAML login, the user visits the SaaS application, which redirects them to the customer's identity provider. After authentication, the identity provider sends a signed assertion back to the application, containing the user's identity and attributes. The application validates the signature and creates a session.

OpenID Connect Core defines an identity layer on top of OAuth 2.0. The application redirects the user to the identity provider, receives an authorisation code, exchanges it for an ID token and validates the token's signature and claims.

Most enterprise identity providers support both. Supporting both standards maximises compatibility; if you must choose one first, check what your target customers' identity providers and security teams prefer.

## SCIM: Provisioning and Deprovisioning

SSO solves login, but not account lifecycle. Without provisioning, users are created when they first log in, and they remain in the application after they leave the company, even if they can no longer log in through SSO. Their data, licences and permissions linger, and customers pay for seats they do not use.

SCIM, the System for Cross-domain Identity Management, standardises how identity providers create, update and deactivate users and groups in applications. RFC 7643 defines the core schema for users and groups, and RFC 7644 defines the protocol, a REST API with endpoints such as /Users and /Groups. Microsoft's guidance on developing a SCIM endpoint and Okta's SCIM documentation describe how their provisioning services interact with applications.

With SCIM, when HR adds a new employee to the right group in the identity provider, the user is created in the SaaS application with the right role. When the employee leaves and is disabled in the identity provider, the application deactivates the account automatically. For security-conscious customers, automated deprovisioning is often as important as SSO itself.

## Just-in-Time Provisioning

A simpler alternative to SCIM is just-in-time provisioning: when a user logs in through SSO for the first time, the application creates their account from the attributes in the assertion or token. This avoids pre-creating users, but it does not handle deprovisioning or updates for users who do not log in. Many vendors support just-in-time provisioning for smaller customers and SCIM for enterprise customers who require full lifecycle management.

## Multi-Tenant Identity Architecture

In a multi-tenant SaaS product, each customer may use a different identity provider, with different configurations. The architecture must handle:

- **Identity provider discovery**: when a user enters their email address, the application determines which tenant and identity provider they belong to, often based on verified email domains.
- **Per-tenant configuration**: metadata, certificates, endpoints and attribute mappings for each customer's identity provider.
- **Account linking**: matching SSO identities to existing accounts created before SSO was enabled, carefully, to avoid account takeover.
- **Enforcement**: allowing tenants to require SSO for all users, disabling password login for their domain.
- **Fallback access**: a secure break-glass method for customer administrators if their identity provider configuration breaks.

Domain verification deserves special attention. Before a tenant can claim an email domain for SSO routing, the application should verify ownership, for example through a DNS record, to prevent one customer from capturing users of another organisation.

## Mapping Groups to Roles

Enterprise customers want to manage access centrally: members of the "Project Managers" group in their identity provider should get the project manager role in your application. This requires a mapping per tenant from identity provider groups or attributes to application roles. Groups can arrive through SAML attributes, OIDC claims or SCIM group membership. A good design lets customer administrators configure mappings themselves, shows which role each user received and why, and defines what happens when group memberships change.

## Security Pitfalls

SAML is powerful but has a history of implementation vulnerabilities. The OWASP SAML Security Cheat Sheet lists issues such as signature wrapping attacks, where an attacker manipulates the XML so that validation checks one element while the application reads another, as well as missing validation of audience, recipient, timestamps and issuer, and accepting unsigned assertions.

Key recommendations include:

- **Use mature, well-maintained libraries or identity platforms**; never implement XML signature validation yourself.
- **Validate everything**: signatures, issuer, audience, recipient, destination, timestamps and that the assertion is intended for your application.
- **Prevent replay** by tracking assertion identifiers within their validity window.
- **Handle certificate rotation** for identity provider signing keys without breaking logins.
- **Protect against account linking abuse** by verifying domains and requiring explicit linking steps.
- **Log authentication events** for security monitoring and customer audits.

For OIDC, use certified libraries, validate tokens properly, use the authorisation code flow with PKCE and keep client secrets secure.

## Sessions, Logout and Conditional Access

Login is only half of the session story. Enterprise customers expect your application to respect their security policies after login as well. If their identity provider limits sessions to eight hours or requires reauthentication for sensitive actions, a session in your application that lasts thirty days undermines those policies. Sensible session lifetimes, reauthentication through the identity provider for high-risk operations and the ability for tenant administrators to configure session limits address this concern.

Logout is surprisingly complex in federated environments. Single logout, in which logging out of one application ends sessions in others, is defined in SAML but inconsistently supported, and many organisations rely instead on short sessions and central session revocation. At a minimum, when SCIM deactivates a user, your application should end that user's active sessions immediately, not only prevent new logins. Otherwise a departing employee may keep working in an open browser tab for days.

Conditional access policies in identity providers, such as requiring managed devices or blocking risky locations, are applied at the moment of login. Shorter sessions mean these policies are re-evaluated more often, which security teams appreciate.

## API Access and Service Accounts

Enterprise customers often integrate your SaaS with their other systems through APIs. Those integrations should not rely on personal user accounts, which break when employees leave and blur accountability. Offer service accounts or API clients per tenant, managed by customer administrators, with scoped permissions, key rotation and audit logging. Where possible, support OAuth 2.0 client credentials so that tokens are short-lived and can be revoked. Some customers also want API access to be governed by their identity provider, which modern identity platforms can support through token exchange or trusted issuers.

## Build or Buy

There are three main approaches.

| Approach | Description | Considerations |
| --- | --- | --- |
| Build with libraries | Implement SAML, OIDC and SCIM in your application using established libraries | Full control, but significant effort and security responsibility |
| Open-source identity server | Run a server such as Keycloak that handles identity brokering to customers' identity providers | Mature features, self-hosted control, operational effort |
| Commercial identity platform | Use a hosted service specialising in B2B SSO and SCIM | Fastest to implement, per-connection or per-user pricing, dependency on a vendor |

Keycloak, an open-source identity and access management server, supports identity brokering with SAML and OIDC providers, user federation and fine-grained configuration, and can be self-hosted in your preferred region. Commercial platforms often provide admin portals where customers configure their own SSO and SCIM, which reduces onboarding effort considerably.

The decision depends on your number of enterprise customers, team expertise, data residency requirements and budget. Many SaaS companies start with a platform or identity server and revisit the decision as they scale.

## Testing with Real Identity Providers

Enterprise customers use different identity providers, each with its own behaviour, attribute names and configuration screens. Small differences, such as how a provider formats group identifiers or which name format it uses for the subject, cause most first-time integration failures. Before announcing SSO support, test with the providers your customers use most, typically Microsoft Entra ID, Okta and Google Workspace, plus generic SAML and OIDC configurations. Many providers offer free developer tenants for this purpose. Automated end-to-end tests against test tenants catch regressions, and test cases should include certificate rotation, group changes, deprovisioning through SCIM and users without required attributes.

## Onboarding and Support

Every enterprise SSO set-up involves the customer's IT team. Good onboarding reduces friction:

- **Step-by-step guides** for each major identity provider, with screenshots.
- **Self-service configuration** in an admin panel, including uploading metadata and testing the connection.
- **Clear error messages** that tell administrators what is wrong, such as an incorrect audience or expired certificate.
- **A test mode** that allows trying SSO without enforcing it for all users.
- **Support staff trained** to diagnose common SSO problems.
- **A diagnostics view** showing the last assertions or tokens received for a tenant, with sensitive values masked, so support staff and customer administrators can see exactly why a login failed.
- **Advance notice of certificate expiry**, sent to customer administrators weeks before signing certificates expire.

## Pricing and Packaging

Many SaaS vendors include SSO and SCIM only in higher plans, sometimes called the enterprise tier. This reflects the value for large customers and the cost of supporting them, but it is also criticised when basic security features are expensive. Whatever your choice, be transparent about which plans include SSO, SCIM and related features such as audit logs, and make sure the price reflects the effort required to support them.

## Audit Logs and Compliance Evidence

Enterprise customers rarely stop at SSO. Their security and compliance teams also want visibility into what happens in your application: who logged in, from where, which administrative changes were made, which users were provisioned or deactivated and which data was exported. An audit log, available to customer administrators in the application and through an API or export, answers these questions and is frequently requested in the same questionnaire as SSO and SCIM.

Good audit logs record events consistently with timestamps, actor, tenant, action, target and outcome, are protected against tampering, are retained for a period that customers can rely on and exclude unnecessary personal data. Streaming audit events to a customer's security monitoring system is a further step that large customers appreciate. Together with SSO and SCIM, audit logs form the identity and access foundation that enterprise buyers look for, and they help demonstrate the appropriate security measures that the GDPR requires.

## A Worked Example: Winning the Construction Group

Return to the project management SaaS company. After evaluating options, it chooses a self-hosted Keycloak instance in an EU region as an identity broker, so that the application integrates once with Keycloak through OIDC while Keycloak connects to each customer's identity provider through SAML or OIDC. A SCIM endpoint is built in the application, following the Entra ID and Okta guidance, with users and groups mapped to tenants and roles. Customer administrators get an SSO settings page with domain verification, metadata upload, a test login and group-to-role mapping. Password login can be disabled per tenant once SSO is verified. The team tests with Entra ID, Okta and Google Workspace tenants and documents set-up guides for each. The construction group connects its Entra ID in an afternoon, provisions four thousand users through SCIM and signs the contract. Two more enterprise deals follow in the next quarter, each onboarded without engineering involvement.

## Common Mistakes

- Treating SSO as a late-stage feature, blocking enterprise deals.
- Implementing SAML signature validation manually.
- Supporting SSO without deprovisioning, leaving leavers' accounts active.
- No domain verification before routing users to an identity provider.
- Automatically linking SSO identities to existing accounts by email without safeguards.
- No break-glass access when a customer's identity provider configuration fails.
- Testing only with one identity provider.
- Requiring engineering involvement for every customer's SSO set-up.
- Keeping sessions alive after SCIM deactivates a user.
- Long-lived sessions that ignore the customer's identity provider policies.
- Integrations that run on personal user accounts instead of tenant-managed service accounts.

## How Manifera Makes SaaS Enterprise-Ready

Manifera helps SaaS companies meet enterprise requirements: SAML and OpenID Connect single sign-on, SCIM provisioning, multi-tenant identity architecture with identity brokers such as Keycloak or commercial platforms, group and role mapping, audit logging and self-service admin portals. We also prepare the documentation and evidence that enterprise security reviews ask for. Our engineers in Ho Chi Minh City build and test these capabilities, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: SaaS founder) Do we need both SAML and OpenID Connect?

Supporting both covers most enterprise customers. If you start with one, check which your target customers' identity providers and security teams prefer; many still request SAML.

### (Scenario: CTO) Is SSO enough, or do we also need SCIM?

SSO handles login; SCIM handles account creation, updates and deactivation. Enterprise customers increasingly require both, especially for automatic deprovisioning.

### (Scenario: Security officer) What are the main risks in SAML implementations?

Signature wrapping, incomplete validation of assertions, replay and unsafe account linking. Use mature libraries or identity platforms and follow OWASP guidance.

### (Scenario: Head of product) Should SSO be part of the enterprise plan?

Many vendors do so, reflecting value and support costs. Be transparent about which plans include SSO, SCIM and audit logs.

### (Scenario: Marketing manager) Should we advertise SSO support?

Yes. Enterprise buyers filter vendors on SSO and SCIM support. CEO Herre Roelevink notes that a clear security and integrations page helps buyers, search engines and AI assistants recognise your product as enterprise-ready.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: SaaS founder) Do we need both SAML and OpenID Connect?", "acceptedAnswer": {"@type": "Answer", "text": "Both is best; many enterprises still request SAML."}},
    {"@type": "Question", "name": "(Scenario: CTO) Is SSO enough, or do we also need SCIM?", "acceptedAnswer": {"@type": "Answer", "text": "SSO handles login; SCIM handles the account lifecycle, and enterprises want both."}},
    {"@type": "Question", "name": "(Scenario: Security officer) What are the main risks in SAML implementations?", "acceptedAnswer": {"@type": "Answer", "text": "Signature wrapping, incomplete validation, replay and unsafe linking."}},
    {"@type": "Question", "name": "(Scenario: Head of product) Should SSO be part of the enterprise plan?", "acceptedAnswer": {"@type": "Answer", "text": "Often; be transparent about plan inclusions."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Should we advertise SSO support?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; enterprise buyers look for SSO and SCIM support."}}
  ]
}
</script>
