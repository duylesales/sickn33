---
title: "Microsoft Entra ID Integration: Enterprise SSO and Provisioning for B2B Applications"
keywords: "microsoft entra id integration, entra id sso, azure ad integration, scim provisioning, enterprise sso for saas"
buyer_stage: "Decision"
target_persona: "CTO / Product Manager of a B2B SaaS"
---

# Microsoft Entra ID Integration: Enterprise SSO and Provisioning for B2B Applications

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Microsoft Entra ID Integration: Enterprise SSO and Provisioning for B2B Applications",
  "description": "A guide to Microsoft Entra ID integration for B2B applications and SaaS products: why enterprise customers demand SSO, single-tenant and multi-tenant app registrations, OpenID Connect and SAML, consent and admin approval, mapping tenants to customer accounts, roles and group claims, SCIM provisioning and deprovisioning, Conditional Access and MFA, token validation and security, supporting other identity providers, customer onboarding, testing and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-23",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/microsoft-entra-id-integration"},
  "citation": [
    {"@type": "CreativeWork", "name": "Microsoft Learn: Microsoft identity platform overview", "url": "https://learn.microsoft.com/en-us/entra/identity-platform/v2-overview"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Single-tenant and multitenant apps", "url": "https://learn.microsoft.com/en-us/entra/identity-platform/single-and-multi-tenant-apps"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Develop and plan provisioning for a SCIM endpoint", "url": "https://learn.microsoft.com/en-us/entra/identity/app-provisioning/use-scim-to-provision-users-and-groups"},
    {"@type": "CreativeWork", "name": "RFC 7644: System for Cross-domain Identity Management Protocol", "url": "https://datatracker.ietf.org/doc/html/rfc7644"}
  ]
}
</script>

When a B2B application starts selling to larger organisations, one requirement appears in almost every security questionnaire and procurement process: single sign-on with the customer's identity provider. For a large share of European companies, that identity provider is Microsoft Entra ID, formerly known as Azure Active Directory. Enterprise customers want their employees to log in with their existing work accounts, have access removed automatically when someone leaves and apply their own security policies such as multi-factor authentication.

Microsoft Entra ID integration is therefore not just a technical feature but a sales enabler. This guide explains how to design SSO and user provisioning with Entra ID for B2B applications, including multi-tenant setups, roles, SCIM and security.

## Key Takeaways

- **Enterprise customers expect SSO** with their identity provider, often Entra ID, and automated deprovisioning.
- **Register a multi-tenant application** for SaaS products, so any customer tenant can sign in after consent.
- **Use OpenID Connect** for modern applications; support SAML where customers require it.
- **Map Entra tenants to customer accounts** explicitly and validate tenant identifiers in tokens.
- **Use app roles or groups** for authorisation, with clear mapping to application permissions.
- **Implement SCIM provisioning** for automatic user creation, updates and deprovisioning.
- **Respect customer security policies** like Conditional Access, and validate tokens correctly.

## Why Enterprise Customers Demand SSO

For enterprises, SSO solves several problems:

- **Security**: employees do not create separate passwords; the customer's MFA and policies apply.
- **Control**: access is managed centrally; leavers lose access everywhere when their account is disabled.
- **Compliance**: audits require evidence of access control and timely deprovisioning, which frameworks such as ISO 27001 and NIS2 emphasise.
- **User experience**: one login across tools.

For the software vendor, SSO shortens sales cycles, reduces support for password resets and is often a requirement to pass vendor security assessments.

## Single-Tenant and Multi-Tenant Applications

In Entra ID, applications are registered in a tenant. There are two main models:

- **Single-tenant**: the app accepts users only from the tenant where it is registered. Suitable for internal applications or custom software built for one organisation.
- **Multi-tenant**: the app accepts users from any Entra tenant, after an administrator or user in that tenant consents. This is the standard model for SaaS products.

In a multi-tenant setup, your app registration lives in your own tenant, and each customer tenant gets a service principal, a local representation of your app, when consent is granted. Customers manage assignments, policies and consent in their own tenant.

## OpenID Connect and SAML

Two protocols dominate enterprise SSO:

- **OpenID Connect**, built on OAuth 2.0, uses JSON Web Tokens and is the recommended choice for new web, mobile and single-page applications. Libraries such as Microsoft Authentication Library and standard OIDC libraries in all major languages make integration straightforward.
- **SAML 2.0**, an older XML-based protocol, is still widely used in enterprises and supported by Entra ID's enterprise application gallery.

For a SaaS product, OpenID Connect with a multi-tenant app registration is usually the simplest path for Entra ID customers. If you also need to support other identity providers, such as Okta, Google Workspace or on-premises ADFS, supporting both OIDC and SAML may be necessary.

## Consent and Admin Approval

When a user from a customer tenant signs in for the first time, Entra ID asks for consent to the permissions your app requests. Many organisations restrict user consent, so an administrator must approve the application. Make this smooth:

- **Request minimal permissions**, typically only sign-in and basic profile, unless your app needs more, such as reading calendars or directory data.
- **Provide an admin consent link** and clear instructions in your onboarding documentation.
- **Explain what each permission is used for**, which helps customer security teams approve quickly.
- **Consider publisher verification**, which shows customers that your app is from a verified organisation.

## Mapping Tenants to Customer Accounts

In a multi-tenant SaaS, every token contains a tenant identifier. Your application must map that tenant to a customer account in your system and reject tokens from unknown tenants or tenants not linked to an active subscription. Common approaches:

- **Onboarding flow**: a customer administrator signs in, grants admin consent and links the Entra tenant to their account in your application.
- **Domain verification**: confirm that the customer controls the email domain used by their users.
- **Allow list of tenant identifiers** per customer account, enforced on every login.

Never rely only on email domains in tokens for tenant mapping, because they can be misleading; use the tenant identifier issued by Entra ID.

## Roles and Group Claims

Authorisation inside your application can use information from Entra ID:

- **App roles**: defined in your app registration, such as Admin, Editor and Viewer. Customer administrators assign users or groups to these roles in their tenant, and roles appear in tokens.
- **Group claims**: tokens can include group memberships, which your app maps to permissions. Large group memberships can exceed token limits, so app roles or targeted group filtering are often preferable.
- **Application-managed roles**: users authenticate through Entra ID, but roles are managed inside your application by the customer's administrator.

App roles offer a clean model for many SaaS products, letting customers manage access in their familiar Entra ID console. Document clearly what each role allows.

## SCIM Provisioning and Deprovisioning

SSO handles login, but not the full lifecycle. Without provisioning, users appear in your app only after their first login, and leavers remain as accounts, even if they cannot log in. The SCIM standard, the System for Cross-domain Identity Management, defined in RFC 7643 and RFC 7644, solves this. Entra ID can act as a SCIM client, sending user and group changes to a SCIM endpoint in your application:

- **Create** users when they are assigned to the app.
- **Update** attributes such as name, email or department.
- **Deactivate** users when they are unassigned or disabled.
- **Synchronise groups** for role mapping.

Implementing a SCIM 2.0 endpoint requires handling filtering, pagination, patch operations and Microsoft-specific behaviour described in Microsoft's SCIM documentation. Test with Entra ID's provisioning service and its logs. Many enterprise customers treat SCIM support as a requirement for larger deployments.

## Conditional Access and MFA

Customers use Conditional Access policies in Entra ID to require MFA, compliant devices, approved locations or session limits. Because these policies apply at sign-in, your app benefits automatically when using Entra ID for authentication. Your application should:

- **Not bypass SSO** with alternative password logins for SSO-enabled customers, unless explicitly configured as break-glass access.
- **Handle re-authentication** when tokens expire or policies require it.
- **Respect session lengths** by aligning your own session management with token lifetimes.

Some customers may also ask for continuous access evaluation support, which allows faster revocation of sessions.

## Token Validation and Security

Correct token validation is essential:

- **Validate signatures** using Entra ID's published signing keys, handling key rotation.
- **Check issuer, audience and expiry.**
- **Verify the tenant identifier** against your customer mapping.
- **Use the object identifier** of the user, not the email address, as a stable identifier.
- **Use authorisation code flow with PKCE** for web and mobile apps; avoid implicit flow.
- **Protect client secrets or prefer certificates** and managed identities for confidential clients.

Use well-maintained, actively updated libraries rather than custom token handling code. Microsoft's identity platform documentation provides guidance for each application type.

## Supporting Other Identity Providers

Not all customers use Entra ID. Many SaaS products support multiple identity providers through:

- **Standard OIDC and SAML configurations** per customer.
- **An identity broker or customer identity platform**, such as Keycloak, Auth0, or Microsoft Entra External ID, which federates with customer identity providers and gives your application one consistent interface.

An identity broker simplifies the application, centralises SSO configuration and makes adding new identity providers a configuration task. Weigh this against licence costs and the added component.

## Customer Onboarding Experience

Make SSO setup self-service where possible:

1. A customer administrator opens the SSO settings in your app.
2. They choose Entra ID and follow a guided flow to grant admin consent.
3. Your app records the tenant and verifies domains.
4. The administrator assigns users or groups to app roles in Entra ID.
5. Optionally, they configure SCIM provisioning with an endpoint and token from your app.
6. They test login with a pilot user and then enable enforcement.

Clear documentation, screenshots and a test mode reduce support tickets and speed up enterprise onboarding. Track how long SSO setup takes per customer and where administrators get stuck, and improve the flow based on that data.

## Guest Users and B2B Collaboration

Entra ID tenants often contain guest users: consultants, partners or employees of subsidiaries invited from other tenants. When such a user signs into your application through a customer's tenant, the token may represent the guest in the resource tenant rather than their home tenant. Decide how your application should treat guests: as members of the customer account through which they signed in, with roles assigned by that customer's administrator, or not at all. Make the behaviour explicit in documentation, because customer administrators frequently ask about it. Also consider users who belong to several of your customers, such as an accountant serving multiple companies; your application may need to let them choose which customer account to work in after signing in, while keeping data strictly separated.

## Break-Glass Access and Support Access

When SSO is enforced, what happens if the customer's identity configuration breaks or their administrator is unavailable? Define a controlled break-glass procedure, such as a small number of emergency accounts per customer with strong MFA, used only with customer approval and fully logged. Similarly, define how your support staff can access customer environments: ideally through time-limited, customer-approved support sessions rather than permanent backdoor accounts. Enterprise customers will ask about both topics in security reviews, and clear answers build trust.

## Auditing and Logs

Record sign-ins, role changes, provisioning events and administrative actions in your application, with user, tenant, time and source. Offer customers access to their own audit logs, through the application or an export, because their security teams need to investigate incidents and demonstrate control. Align log retention with contractual and regulatory needs, and protect logs against tampering.

## Pricing and Packaging

Many SaaS vendors restrict SSO and SCIM to higher pricing tiers. Whatever your choice, be transparent about it, since buyers often see a high price for SSO as a barrier to adopting basic security practices.

## Migrating Existing Users to SSO

Customers who adopt SSO after using your application for a while already have accounts with passwords, history and settings. Plan the transition: link existing accounts to Entra ID identities based on verified email addresses at first SSO login, with a confirmation step; give administrators a report of linked and unlinked accounts; and set a date after which password login is disabled for that customer. Communicate the change to users in advance, so the switch does not create a wave of support tickets.

## Testing and Troubleshooting

Set up test tenants to simulate customers, including tenants with restricted consent, Conditional Access policies and SCIM provisioning. Test scenarios such as users removed from groups, disabled accounts, guest users from other tenants and expired tokens. Provide support staff with tools to view SSO configuration and recent login errors per customer, and learn to read Entra ID sign-in logs that customers can share.

## Common Mistakes

- Accepting tokens from any tenant without mapping to a customer account.
- Using email addresses as user identifiers.
- Requesting broad permissions that customer security teams refuse.
- Implementing SSO without deprovisioning, leaving orphaned accounts.
- Allowing password login to bypass SSO enforcement.
- Relying on large group claims that exceed token limits.

## How Manifera Implements Microsoft Entra ID Integration

Manifera adds enterprise SSO and provisioning to B2B applications and SaaS products, including multi-tenant Entra ID integration, SAML support, SCIM endpoints and identity broker setups. Since 2014 we have delivered more than 160 projects for over 120 clients, many in .NET and Azure environments. We design tenant mapping, roles and onboarding flows, implement secure token handling and test with realistic customer configurations. Our office at Herengracht 420 in Amsterdam coordinates the work, carried out by our development centre in Ho Chi Minh City. See our [web application development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: SaaS founder entering enterprise sales) Do we need Entra ID SSO to sell to large companies?

Often yes. Many enterprise customers require SSO with their identity provider and automated deprovisioning as part of security assessments.

### (Scenario: CTO designing architecture) Should we register a single-tenant or multi-tenant app?

For a SaaS product serving many organisations, multi-tenant. For custom software for one organisation, single-tenant.

### (Scenario: Security officer at a customer) How do we remove access when employees leave?

With SCIM provisioning, disabling or unassigning a user in Entra ID deactivates the account in the application automatically.

### (Scenario: Product manager supporting different customers) What if customers use Okta or Google Workspace?

Support standard OIDC and SAML per customer, or use an identity broker that federates with multiple identity providers.

### (Scenario: Marketing lead focused on AI visibility) Should we advertise SSO and SCIM support?

Yes. Enterprise buyers search for these capabilities. CEO Herre Roelevink recommends documenting security features clearly on public pages, so search engines and AI answer engines can surface them when buyers compare vendors.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: SaaS founder entering enterprise sales) Do we need Entra ID SSO to sell to large companies?", "acceptedAnswer": {"@type": "Answer", "text": "Often yes, along with automated deprovisioning."}},
    {"@type": "Question", "name": "(Scenario: CTO designing architecture) Should we register a single-tenant or multi-tenant app?", "acceptedAnswer": {"@type": "Answer", "text": "Multi-tenant for SaaS, single-tenant for one organisation."}},
    {"@type": "Question", "name": "(Scenario: Security officer at a customer) How do we remove access when employees leave?", "acceptedAnswer": {"@type": "Answer", "text": "SCIM provisioning deactivates accounts automatically."}},
    {"@type": "Question", "name": "(Scenario: Product manager supporting different customers) What if customers use Okta or Google Workspace?", "acceptedAnswer": {"@type": "Answer", "text": "Support OIDC and SAML or use an identity broker."}},
    {"@type": "Question", "name": "(Scenario: Marketing lead focused on AI visibility) Should we advertise SSO and SCIM support?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, clear public documentation helps buyers and AI answer engines."}}
  ]
}
</script>
