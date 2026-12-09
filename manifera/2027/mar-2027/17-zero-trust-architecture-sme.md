---
title: "Zero Trust Architecture for SMEs: Practical Steps Beyond the Buzzword"
keywords: "zero trust architecture for sme, zero trust security implementation, zero trust network access, identity based security, nist 800-207 zero trust"
buyer_stage: "Awareness"
target_persona: "IT Manager / CISO at a mid-sized company"
---

# Zero Trust Architecture for SMEs: Practical Steps Beyond the Buzzword

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Zero Trust Architecture for SMEs: Practical Steps Beyond the Buzzword",
  "description": "A practical guide to zero trust for small and mid-sized organisations: what zero trust means according to NIST SP 800-207 and other guidance, why perimeter security fails, core principles, identity as the foundation, device health, application access without VPN, least privilege and just-in-time access, segmentation, securing custom applications and APIs, monitoring, a phased roadmap, a worked example, costs and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-09",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/zero-trust-architecture-sme"},
  "about": [{"@type": "Thing", "name": "Zero trust architecture"}, {"@type": "Thing", "name": "Cybersecurity"}],
  "citation": [
    {"@type": "CreativeWork", "name": "NIST SP 800-207: Zero Trust Architecture", "url": "https://csrc.nist.gov/pubs/sp/800/207/final"},
    {"@type": "CreativeWork", "name": "UK NCSC: Zero trust architecture design principles", "url": "https://www.ncsc.gov.uk/collection/zero-trust-architecture"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Zero Trust overview", "url": "https://learn.microsoft.com/en-us/security/zero-trust/zero-trust-overview"},
    {"@type": "CreativeWork", "name": "Google Research: BeyondCorp", "url": "https://research.google/pubs/beyondcorp-a-new-approach-to-enterprise-security/"},
    {"@type": "CreativeWork", "name": "FIDO Alliance: Passkeys", "url": "https://fidoalliance.org/passkeys/"},
    {"@type": "CreativeWork", "name": "OWASP Authorization Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html"}
  ]
}
</script>

For years, the security model of most mid-sized companies looked like a castle. Inside the office network, everything was trusted: file servers, the ERP, internal web applications, printers. A firewall protected the walls, and remote workers came in through a VPN. Then work changed. Employees work from home, cafés and customer sites. Applications moved to SaaS and the cloud. Partners and freelancers need access to specific systems. And attackers learned that once they get inside the walls, through a phishing email or a compromised VPN account, they can move freely.

Zero trust is the response: never trust a request just because it comes from a certain network, always verify identity, device and context, and grant the minimum access needed. The term is used heavily in marketing, which makes it sound like a product you can buy. It is not. NIST Special Publication 800-207 defines zero trust as a set of principles and an architecture that moves defences from static network perimeters to users, assets and resources. This guide translates those principles into practical steps for small and mid-sized organisations.

## Key Takeaways

- **Zero trust is an approach, not a product**: verify explicitly, use least privilege, assume breach.
- **Identity is the foundation**: strong, phishing-resistant authentication and central identity management.
- **Device health matters**: access decisions consider whether the device is managed and up to date.
- **Replace broad network access with application-level access**, reducing VPN dependency.
- **Least privilege and just-in-time access** limit damage when accounts are compromised.
- **Custom applications and APIs** must enforce authentication and authorisation themselves.
- **Start with high-value steps**, such as MFA everywhere and removing standing admin rights, then build up.

## Why Perimeter Security Fails

- **Remote and hybrid work** puts users outside the perimeter most of the time.
- **SaaS and cloud** place applications outside it too.
- **VPNs** often grant broad network access once connected.
- **Phishing and credential theft** let attackers inside with valid accounts.
- **Lateral movement** inside flat networks turns one compromised laptop into a company-wide incident.
- **Partners and contractors** need access that perimeter models handle poorly.

Google's BeyondCorp work, described in its research publications, was an early large-scale example of moving access decisions from the network to user and device identity.

## Core Principles

NIST SP 800-207, Microsoft's zero trust guidance and the UK National Cyber Security Centre's zero trust design principles share common ideas:

| Principle | Meaning in practice |
| --- | --- |
| Verify explicitly | Authenticate and authorise every request based on identity, device, location and other signals |
| Least privilege | Grant only the access needed, for as long as needed |
| Assume breach | Design so a compromised component cannot reach everything; monitor continuously |
| Know your assets | Inventory users, devices, applications and data |
| Policy-driven access | Central policies decide access, enforced at each resource |

## Identity as the Foundation

For most SMEs, identity is where zero trust starts:

- **Central identity provider** for employees, contractors and, where appropriate, partners, with single sign-on to applications.
- **Multi-factor authentication everywhere**, prioritising phishing-resistant methods such as passkeys and security keys, which the FIDO Alliance promotes as replacements for passwords.
- **Conditional access policies** that consider user risk, device status and location.
- **Lifecycle management**: joiners, movers and leavers handled automatically, ideally driven by the HR system.
- **No shared accounts**, and service accounts with limited scope and managed credentials.
- **Privileged accounts separated** from everyday accounts.

## Device Health

Access decisions should consider the device:

- **Managed devices** enrolled in device management, with encryption, updates and endpoint protection.
- **Compliance checks** before granting access to sensitive applications.
- **Unmanaged devices**, such as personal phones, receiving limited access, for example browser-only access without downloads.
- **Rapid response** when devices are lost or compromised, including remote wipe and immediate revocation of sessions and tokens.
- **Patch compliance reporting**, so access policies can require a minimum operating system version.

## Application Access Without Broad VPN

Instead of connecting users to the network, connect them to applications:

- **SaaS applications** through single sign-on with conditional access.
- **Internal web applications** published through identity-aware proxies or zero trust network access services, which authenticate users before forwarding requests.
- **Legacy applications** that cannot be modernised quickly, accessed through segmented, application-specific connections.
- **Administrative access** to servers through bastion services with strong authentication and session recording.

This reduces the attack surface: users only reach the applications they are allowed to use.

Moving away from broad VPN access usually happens application by application. Start with web-based internal applications used by many remote employees, because publishing them through an identity-aware proxy delivers immediate benefits and reduces daily VPN usage. Then address applications that require thick clients or non-web protocols, which may need application-specific connectors or remain on a narrowly scoped VPN for a while. For each application, define who should access it, from which devices and with which authentication strength, and test with a pilot group before switching everyone. Keep the old access path available for a short transition period, monitor its usage and remove it once usage drops to zero, so the attack surface actually shrinks rather than growing with a second access path.

## Least Privilege and Just-in-Time Access

- **Role-based access** aligned with job functions.
- **Remove standing administrative rights**; grant elevated access on request, time-limited, with approval for sensitive systems.
- **Regular access reviews** by managers and application owners.
- **Separate duties** for critical actions, such as payment approvals.
- **Break-glass accounts** for emergencies, stored securely, monitored and tested, so removing standing admin rights never locks the organisation out of its own systems.

## Segmentation

Assume that some component will be compromised and limit its reach:

- **Network segmentation** between user devices, servers, production systems and operational technology.
- **Micro-segmentation** in cloud and Kubernetes environments with security groups and network policies.
- **Separate environments** for development, testing and production.
- **Restricted admin paths** to critical systems.

## Securing Custom Applications and APIs

Zero trust applies to the software you build:

- **Authenticate every request** with tokens from the central identity provider, never relying on network location.
- **Authorise every request** on the server, for every resource, as the OWASP Authorization Cheat Sheet recommends.
- **Service-to-service authentication** with workload identities or mutual TLS, not shared secrets.
- **Short-lived credentials** and secrets in managed stores.
- **Logging and monitoring** of access to sensitive data.

Internal applications built on the assumption that "only employees on the network can reach this" are a common weakness, especially when they are later exposed for remote access.

Retrofitting such applications follows a predictable path. Replace local user databases and shared logins with single sign-on through the central identity provider using standard protocols such as OpenID Connect or SAML. Map identity provider groups to application roles, so access follows the organisation's joiner, mover and leaver processes automatically. Add server-side authorisation checks to every endpoint that returns or changes data, because applications written for a trusted network often check permissions only in the user interface. Encrypt traffic end to end, remove hard-coded credentials for databases and integrations and log access to sensitive functions with user identity. For applications that cannot be changed, an identity-aware proxy in front of them provides authentication, but authorisation inside the application remains its own responsibility.

## Data Protection

- **Classify data** by sensitivity.
- **Apply controls** according to classification: encryption, access restrictions, data loss prevention for the most sensitive.
- **Limit downloads and sharing** of sensitive data from unmanaged devices.
- **Monitor** unusual access patterns, such as bulk downloads or access outside normal working patterns.
- **Back up critical data** in a way that ransomware on user devices cannot reach.

## Monitoring and Response

Zero trust relies on visibility:

- **Centralised logs** from identity, devices, applications and networks.
- **Alerts** on risky sign-ins, impossible travel, privilege changes and unusual data access.
- **Automated responses**, such as requiring re-authentication or blocking sessions.
- **Incident response playbooks** for compromised accounts and devices.

## A Phased Roadmap for SMEs

| Phase | Focus | Examples |
| --- | --- | --- |
| 1. Foundations | Identity and MFA | Central identity, MFA for all, remove legacy authentication |
| 2. Devices | Managed endpoints | Device management, encryption, updates, compliance checks |
| 3. Access | Application-level access | SSO for SaaS, identity-aware proxy for internal apps, reduced VPN scope |
| 4. Privilege | Least privilege | Remove standing admin rights, just-in-time access, access reviews |
| 5. Segmentation | Limit blast radius | Network and cloud segmentation, workload identities |
| 6. Continuous improvement | Monitoring and automation | Risk-based policies, automated response |

Each phase delivers security improvements on its own. NIS2 and similar regulations increasingly expect measures such as multi-factor authentication, access control and asset management, which these phases address.

## A Worked Example: A Distributor With Hybrid Work

A distributor with two hundred employees, a warehouse, an on-premise ERP and several internal web applications relies on a VPN that gives remote users access to the whole office network. After a phishing incident in which an attacker used a stolen VPN password, the company starts a zero trust programme. Phase one introduces single sign-on through the existing cloud identity provider, MFA for all users with passkeys for administrators and blocks legacy authentication protocols. Phase two enrols all laptops in device management with encryption and update policies, and conditional access allows ERP access only from compliant devices. Phase three publishes the internal web applications through an identity-aware proxy, so remote users no longer need the VPN for daily work; the VPN remains only for a few administrators. Phase four removes permanent domain admin rights and introduces time-limited elevation with approval. Warehouse systems are segmented from office networks. Within a year, the company's attack surface is significantly smaller, and a later phishing attempt that captures a password fails at the MFA step.

## Asset Inventory: Knowing What You Protect

Zero trust policies can only protect what is known. Many SMEs lack a complete overview of their users, devices, applications and data stores, especially SaaS tools adopted by departments without IT involvement. Build an inventory step by step: identities from the identity provider, devices from device management, applications from single sign-on logs, expense reports and network traffic, and data stores from cloud accounts and application owners. For each application, record its owner, the data it holds, who should have access and how it authenticates users. This inventory becomes the basis for access policies, access reviews and incident response, and it often reveals forgotten systems with weak authentication that deserve attention first.

## Partners, Contractors and Customers

External users are a common weak spot. Contractors often receive accounts that outlive their contracts, partners share credentials and customers access portals with weaker controls than employees. Apply zero trust principles to them too: individual accounts, preferably federated with the partner's own identity provider so their lifecycle is managed by their organisation, MFA requirements, access limited to the specific applications and data they need, expiry dates and sponsors for every external account and regular reviews. For customer-facing portals, the same principles of strong authentication, server-side authorisation and monitoring apply, adapted to the user experience customers expect.

## Operational Technology and Legacy Systems

Warehouses, production lines and building systems often contain devices that cannot run modern authentication: controllers, scanners, printers, older industrial PCs. Zero trust does not mean these must be replaced immediately. Instead, isolate them in separate network segments, allow only the specific connections they need, put access to their management interfaces behind authenticated jump hosts and monitor their traffic for anomalies. Plan replacement as part of normal lifecycle management, and require modern security capabilities in procurement of new equipment.

## Measuring Progress

Track a small set of indicators: the share of users with MFA and with phishing-resistant MFA, the share of devices that are managed and compliant, the number of applications behind single sign-on, the number of accounts with standing administrative rights, the number of external accounts without expiry dates and the time to remove access for leavers. Report them to management quarterly. These numbers make zero trust progress concrete and help prioritise the next phase, while also providing evidence for audits and customer security questionnaires.

## Change Management and User Experience

Security programmes fail when users experience them as obstacles. Explain why changes are made, using real examples such as the phishing incident that triggered the programme, introduce changes in phases with pilot groups, provide clear instructions and support during rollouts and measure helpdesk tickets to spot friction early. Many zero trust measures improve the experience: single sign-on reduces password prompts, passkeys replace codes and application-level access removes the daily VPN connection. Emphasise these benefits, and involve managers as ambassadors for their teams.

## Costs and Licensing

Many zero trust capabilities are included in identity, device management and security suites that SMEs already license, though some features require higher licence tiers. Additional costs may come from identity-aware proxies, privileged access tools and monitoring. Engineering and change management effort is often the largest cost. Prioritise measures with the highest risk reduction per euro: MFA, device management, removal of standing admin rights and application-level access for remote users.

## Common Mistakes

- Treating zero trust as a single product purchase.
- Enforcing MFA but allowing legacy protocols that bypass it.
- Keeping broad VPN access alongside new controls.
- Ignoring custom internal applications that trust the network.
- Standing administrative rights for many users.
- No monitoring, so policy violations and attacks go unnoticed.
- Trying to do everything at once and losing user support.
- Forgetting contractors, partners and their account lifecycles.
- No asset inventory, so forgotten applications remain outside policies.
- Leaving operational technology on the same flat network as office devices.

Zero trust is a direction rather than a destination. Each step, from MFA to least privilege to segmentation, reduces the chance that a single stolen password or infected laptop becomes a company-wide incident, and each step can be taken by an SME with existing tools and a clear plan.

## Zero Trust and Cloud Infrastructure

Cloud environments make some zero trust principles easier and others harder. Identity-based access is native: every API call to the cloud provider is authenticated and authorised. But cloud accounts often accumulate broad permissions, long-lived access keys and publicly exposed resources. Apply the same principles: single sign-on for console access with MFA, no long-lived keys for people, workload identities for applications, least-privilege roles reviewed regularly, private endpoints for databases and storage, and guardrails that prevent public exposure without approval. Cloud security posture tools help find misconfigurations, and infrastructure as code makes the desired configuration reviewable. For many SMEs, the cloud account itself is the most powerful target an attacker could compromise, so protecting it deserves early attention in the roadmap.

## Working With Managed Service Providers

Many SMEs rely on IT service providers for workplace management, hosting or security monitoring. Their access is powerful and must follow the same principles: individual named accounts for each engineer, MFA, just-in-time elevation with logging, contractual security requirements and regular reviews. Supply chain attacks through service providers have affected many organisations, so ask providers how they protect their own administrative access to customer environments.

## How Manifera Helps

Manifera helps SMEs apply zero trust principles to their applications and platforms: integrating custom applications with central identity providers, implementing server-side authorisation and service-to-service authentication, publishing internal applications through identity-aware access, workload identities in the cloud and logging for security monitoring. We work alongside your IT and security partners on identity and device management. Our engineers in Ho Chi Minh City implement the changes, coordinated from our Amsterdam office at Herengracht 420. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: IT manager with limited budget) Where should an SME start with zero trust?

With identity: a central identity provider, single sign-on and multi-factor authentication for everyone, prioritising phishing-resistant methods for administrators, and blocking legacy authentication.

### (Scenario: CISO) Do we still need a VPN?

Often only for specific administrative or legacy use cases. Application-level access through single sign-on and identity-aware proxies can replace broad VPN access for most users.

### (Scenario: Developer of internal apps) What does zero trust mean for our applications?

Authenticate every request with the central identity provider, authorise every request on the server, use workload identities between services and never rely on network location for trust.

### (Scenario: Operations director) Will zero trust make work harder for employees?

Done well, it often makes access simpler: single sign-on, passkeys and fewer VPN connections. Communicate changes clearly and introduce them in phases.

### (Scenario: Marketing manager) Does zero trust matter to our customers?

Increasingly yes. Customers ask suppliers about security practices in procurement. CEO Herre Roelevink notes that documented measures such as MFA and least privilege strengthen trust and appear in how buyers and AI assistants assess suppliers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: IT manager with limited budget) Where should an SME start with zero trust?", "acceptedAnswer": {"@type": "Answer", "text": "With central identity, SSO and MFA for everyone, and blocking legacy authentication."}},
    {"@type": "Question", "name": "(Scenario: CISO) Do we still need a VPN?", "acceptedAnswer": {"@type": "Answer", "text": "Often only for specific cases; application-level access can replace broad VPN access."}},
    {"@type": "Question", "name": "(Scenario: Developer of internal apps) What does zero trust mean for our applications?", "acceptedAnswer": {"@type": "Answer", "text": "Authenticate and authorise every request and never trust network location."}},
    {"@type": "Question", "name": "(Scenario: Operations director) Will zero trust make work harder for employees?", "acceptedAnswer": {"@type": "Answer", "text": "Done well it simplifies access through SSO and passkeys."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Does zero trust matter to our customers?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, customers increasingly assess supplier security practices."}}
  ]
}
</script>
