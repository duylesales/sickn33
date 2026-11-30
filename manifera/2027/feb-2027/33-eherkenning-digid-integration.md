---
title: "eHerkenning and DigiD Integration: Secure Login for Dutch Government and Healthcare Portals"
keywords: "eherkenning integration, digid koppeling, eherkenning makelaar, saml digid integration, dutch government portal development"
buyer_stage: "Consideration"
target_persona: "CTO / Product Owner at a GovTech or healthcare software supplier"
---

# eHerkenning and DigiD Integration: Secure Login for Dutch Government and Healthcare Portals

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "eHerkenning and DigiD Integration: Secure Login for Dutch Government and Healthcare Portals",
  "description": "A practical guide to integrating DigiD and eHerkenning into portals and applications in the Netherlands: who may use which means, assurance levels, the role of Logius and eHerkenning brokers, SAML-based integration, architecture options, authorisation and representation, session handling, security assessments, testing, accessibility, the European Digital Identity Wallet and a project plan.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-16",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/eherkenning-digid-integration"},
  "about": [{"@type": "Thing", "name": "DigiD"}, {"@type": "Thing", "name": "eHerkenning"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Logius: DigiD", "url": "https://www.logius.nl/domeinen/toegang/digid"},
    {"@type": "CreativeWork", "name": "Logius: eHerkenning", "url": "https://www.logius.nl/domeinen/toegang/eherkenning"},
    {"@type": "CreativeWork", "name": "eHerkenning", "url": "https://www.eherkenning.nl/"},
    {"@type": "CreativeWork", "name": "DigiD", "url": "https://www.digid.nl/"},
    {"@type": "CreativeWork", "name": "Forum Standaardisatie", "url": "https://www.forumstandaardisatie.nl/"},
    {"@type": "CreativeWork", "name": "OWASP Authentication Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html"}
  ]
}
</script>

In the Netherlands, citizens log in to government services with DigiD, and businesses use eHerkenning to act on behalf of their company. For a municipality's permit portal, a healthcare insurer's customer environment, a pension fund's participant portal or a platform where companies submit subsidy applications, integrating these login means is not optional: it is how users expect to identify themselves, and often what regulations require for the level of assurance involved.

For software suppliers building such portals, DigiD and eHerkenning integration is a project with its own rules. Access to DigiD is restricted to organisations with a public task, eHerkenning works through a market of certified brokers, both use federation protocols with strict security requirements, and both come with assessments, test procedures and contractual steps that take time. This guide explains how the systems work, which architecture choices matter and how to plan an integration so it does not become the critical path of your project.

## Key Takeaways

- **DigiD is for citizens**, eHerkenning is for businesses and organisations acting through employees or representatives.
- **Not every organisation may use DigiD**: it is available to government bodies and organisations with a public task, such as many healthcare, education and pension organisations.
- **eHerkenning works through certified brokers**, with assurance levels that match the risk of the service.
- **Integration is federation-based**, traditionally using SAML, with strict requirements on metadata, certificates and session handling.
- **Plan for assessments, contracts and test environments**: they often take longer than the development itself.
- **Authentication is not authorisation**: you still need to determine what the identified person may do, including representation on behalf of others.

## DigiD and eHerkenning in Brief

| Aspect | DigiD | eHerkenning |
| --- | --- | --- |
| Users | Dutch citizens and residents with a citizen service number | Employees and representatives of businesses and organisations |
| Identifier provided | Citizen service number (BSN) to authorised service providers | Company identifier (such as KvK number) and information about the acting person and authorisations |
| Scheme management | Operated by Logius on behalf of the Dutch government | Scheme managed under government oversight, with Logius involved; delivered by certified market parties |
| Who may connect | Government organisations and organisations with a public task | Government and private service providers that require business login |
| Assurance levels | Several levels, from basic username and password to substantial and high with the app or identity document | Levels aligned with European eIDAS assurance levels, from low to high |

Logius, the digital government service of the Dutch Ministry of the Interior, describes DigiD and eHerkenning on its website, including connection requirements and documentation. The eHerkenning website lists brokers and explains the assurance levels available to businesses.

## Who May Use DigiD?

DigiD provides access to the citizen service number, which is sensitive personal data. Its use is therefore limited to organisations that are legally permitted to process the BSN and have a public task: government bodies at national, provincial and municipal level, and private organisations with a public or semi-public role, such as many healthcare providers and insurers, pension funds and educational institutions. Commercial companies without such a task generally cannot connect to DigiD. If you are a software supplier, the DigiD connection is normally held by your client, the organisation with the public task, while you build and operate the technical integration on their behalf.

## Assurance Levels: Matching Login Strength to Risk

Both systems offer multiple assurance levels. The required level depends on the sensitivity of the service and the data involved. Viewing general information may require a lower level; accessing medical records, financial details or submitting legally binding applications requires a higher one. Organisations determine the appropriate level through a risk assessment, and Dutch government guidance links assurance levels to the classification of services. European eIDAS levels (low, substantial, high) provide the common framework.

Design your application so the required level can differ per function. A portal might allow users to view the status of an application at one level and require a higher level to change bank details.

## How Integration Works

DigiD and eHerkenning use federated authentication: your application does not handle the user's credentials. Instead:

1. **The user starts login** in your portal and is redirected to DigiD or to the eHerkenning broker of their choice.
2. **The user authenticates** at the identity provider, for example with the DigiD app or their eHerkenning means.
3. **The identity provider returns an assertion** to your application, containing identity attributes and the achieved assurance level.
4. **Your application validates the assertion** and creates a session.

Traditionally, both systems use SAML 2.0, with signed and often encrypted messages, exchanged metadata and certificates. Newer integration options and protocols are being introduced over time, so check the current technical documentation from Logius and your eHerkenning broker for the supported interfaces.

### The eHerkenning Broker

For eHerkenning, service providers connect to a broker, a certified party that connects to all eHerkenning identity providers on their behalf. You choose a broker, sign an agreement and integrate with that broker's interface. The broker handles connections to the various identity providers that issue eHerkenning means to businesses.

### DigiD Connection

For DigiD, the organisation with a public task applies for a connection with Logius, meets the requirements and integrates with the DigiD interface. Requirements include security measures for the web application, often verified through a security assessment.

## Architecture Options

How do you integrate these federations into your application landscape?

| Option | Description | Considerations |
| --- | --- | --- |
| Direct integration in the application | The application implements the SAML service provider role itself | Simple for one application, but security-sensitive code in each app |
| Central identity broker or gateway | An identity platform handles DigiD and eHerkenning and issues tokens (for example OpenID Connect) to applications | Reuse across applications, modern protocols for apps, single place for security controls |
| Supplier or platform service | A hosted service from an identity provider or platform specialised in Dutch government login | Faster start, dependency on vendor |

For organisations with several portals, a central identity gateway is usually the best choice: it translates DigiD and eHerkenning assertions into tokens that applications understand, keeps certificate management and logging in one place and simplifies future changes.

## Authorisation and Representation

Authentication tells you who the user is. Authorisation decides what they may do. In this context, authorisation can be complex:

- **Citizens acting for others**: a parent acting for a child, a guardian for an adult or an authorised representative. Dutch government offers mechanisms for authorisations, and your application must handle them correctly where relevant.
- **Employees acting for companies**: eHerkenning includes information about which company and which service the employee is authorised for, depending on how authorisations are registered with their eHerkenning provider.
- **Intermediaries**: accountants or advisors acting for multiple clients.

Model these relationships explicitly in your application and test them thoroughly. Errors here can expose one person's data to another.

## Handling the Citizen Service Number

The BSN is subject to strict legal rules. Process it only where permitted, store it only when necessary, protect it with encryption and access controls and never use it as a general identifier in URLs, logs or analytics. Map it to an internal identifier for use within your systems where possible.

## Session Management and Security

Requirements typically cover:

- **Secure session handling**: secure cookies, appropriate timeouts and proper logout, including single logout where supported.
- **Validation of assertions**: signatures, audience, timestamps and replay protection.
- **Certificate management**: renewal of certificates used for signing and encryption before expiry, a common cause of outages.
- **Logging and monitoring** of authentication events without logging sensitive attributes unnecessarily.
- **Web application security** following recognised standards, as DigiD connections require security assessments of the application.

The OWASP Authentication Cheat Sheet and OWASP ASVS provide relevant requirements for the surrounding application.

## Security Assessments

DigiD connections require regular security assessments, covering the web application and its environment against a defined set of norms. Plan for:

- **Preparing documentation** of architecture and controls.
- **Penetration tests** and configuration reviews.
- **Remediation** of findings before going live.
- **Periodic reassessment** while the connection is active.

Engage an assessor early. Late findings can delay go-live by weeks.

## Testing and Environments

Both DigiD and eHerkenning provide test or pre-production environments with test accounts. Plan:

- **Integration testing** in pre-production with test identities at different assurance levels.
- **Testing of representation scenarios** with appropriate test data.
- **Error scenarios**: cancelled logins, insufficient assurance level, expired sessions.
- **Certificate rollover tests** before certificates expire.

Access to test environments requires the contractual steps to be completed, so start them early.

## User Experience and Accessibility

Login is the gateway to your service. Good practices:

- **Use official logos and naming** according to the scheme guidelines.
- **Explain which login method to use** for which purpose, for example DigiD for personal matters and eHerkenning for business matters.
- **Handle errors kindly**, explaining what to do when login fails or the assurance level is insufficient.
- **Ensure accessibility** of your own login pages and flows, in line with the accessibility requirements that apply to government and many public services, such as those promoted through the Dutch Digitoegankelijk programme.

## Hosting, Operations and Data Location

Portals that use DigiD or eHerkenning typically process sensitive personal data, sometimes including health or financial information. Hosting choices matter: most clients in this sector require hosting within the EU, often in the Netherlands, with documented security controls, backups and incident procedures. Operations must cover certificate renewals, monitoring of login success rates, timely patching and on-call support for outages. Login problems are highly visible, because citizens and businesses cannot reach their services, so treat the identity gateway as a critical component with its own availability targets and runbooks. When a software supplier operates the platform for a public organisation, the data processing agreement, security responsibilities and the procedure for notifying incidents should be explicit.

## Linking Login to Back-Office Systems

Login is only the first step. After authentication, the portal must retrieve the right records from back-office systems: case management, client administration, benefits systems or policy administration. This means mapping the identifier from the assertion, such as the BSN or company number, to internal records securely, often through an integration layer that applies the same access rules as the portal. Design these lookups carefully: a missing filter here can show one citizen's file to another even when the login itself is perfectly secure. Log access to sensitive records with the identity of the logged-in user, and make it possible to answer the question "who looked at this file and when?", which privacy officers and citizens may ask.

## Mobile Apps and Government Login

Mobile apps for citizens or businesses can also use DigiD and eHerkenning, typically by opening the login flow in a secure system browser and returning to the app, rather than embedding credentials in the app itself. Follow the integration guidelines of Logius and your broker for app scenarios, keep tokens in secure device storage and design re-authentication for sensitive actions. Test the flow on both platforms, including switching between the app and the DigiD app on the same device, which is a common source of usability issues.

## Standards and the Bigger Picture

Forum Standaardisatie maintains the list of open standards that Dutch government organisations must apply or explain why not. Several relate to authentication, federation and secure communication, such as SAML for federated identity in certain contexts and secure transport standards. Suppliers to government should be familiar with this list, because tenders often refer to it.

At European level, the revised eIDAS framework introduces the European Digital Identity Wallet, which member states are rolling out. Over time, wallets may become an additional way for citizens and businesses to identify themselves and share verified attributes. Designing your identity integration around a central gateway makes it easier to add new means as they become available.

## Privacy by Design

Government and healthcare portals carry special privacy obligations. Conduct a data protection impact assessment where processing is likely to result in high risk, which is common for portals that combine identification with sensitive records. Minimise the attributes you request from identity providers to what each function needs, define retention periods for authentication logs and session data, restrict administrative access to personal data, and inform users clearly about what happens with their data. Privacy officers should be involved from the requirements phase, not only at the end, because their input often affects architecture decisions such as where identifiers are stored and how logs are handled.

## A Worked Example: A Subsidy Application Portal

Consider a regional authority that launches a portal where companies apply for innovation subsidies, and where individual entrepreneurs without a registered company may also apply. Companies log in with eHerkenning at a level that matches the financial and legal significance of the application; sole traders may use DigiD where the authority's legal basis allows it. A central identity gateway handles both federations and issues tokens to the portal application. The portal stores the company number or an internal person identifier, never the citizen service number in general tables. Advisors applying on behalf of several clients use eHerkenning authorisations registered for each client, and the portal shows only applications of the companies they represent. Viewing the status of an application requires a lower assurance level than submitting a new one or changing payment details. A security assessment and accessibility review precede go-live, and the first weeks of operation include daily monitoring of login errors, which reveals that some users choose DigiD when they should use eHerkenning, prompting clearer guidance on the login page.

## Project Plan

A typical integration project:

1. **Determine requirements**: which users, which assurance levels per function, which representation scenarios.
2. **Contractual steps**: DigiD connection application by the organisation with a public task; eHerkenning broker selection and agreement.
3. **Architecture decision**: direct integration or central gateway.
4. **Development**: service provider implementation, session management, authorisation logic.
5. **Security assessment preparation** and remediation.
6. **Integration testing** in pre-production.
7. **Go-live** with monitoring of login success rates and errors.
8. **Operations**: certificate renewals, reassessments, updates to interfaces.

Allow ample time for steps 2 and 5. Development is rarely the bottleneck.

## Common Mistakes

- Assuming a commercial company can connect to DigiD.
- Starting contractual and assessment steps too late.
- Choosing a single assurance level for all functions.
- Using the BSN as a general identifier across systems.
- Forgetting certificate renewal procedures.
- Ignoring representation scenarios until users report problems.
- Securing the login carefully but forgetting authorisation checks on back-office lookups.
- Treating the identity gateway as a minor component without monitoring and on-call support.

Government login integrations reward early planning and careful design. Start the contracts and assessments on day one, centralise the integration and put as much care into what happens after login as into the login itself.

## How Manifera Builds Government and Healthcare Portals

Manifera builds portals and applications for organisations in the Dutch public and semi-public sector and for their software suppliers, including DigiD and eHerkenning integrations through central identity gateways, authorisation and representation logic, secure session management and preparation for security assessments. Our Amsterdam office at Herengracht 420 works with your project leaders, privacy officers and assessors, while our engineering team in Ho Chi Minh City builds and tests the solution under strict access controls. Since 2014 we have delivered more than 160 projects for over 120 clients. See our [web app development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO of a GovTech supplier) Can our company connect our product directly to DigiD?

Usually the connection is held by your client, the organisation with a public task, while you build and operate the integration on their behalf. Commercial companies without a public task generally cannot use DigiD.

### (Scenario: Product owner of a business portal) How do businesses log in to our portal?

Through eHerkenning, via a certified broker that you contract. Employees log in with their company's eHerkenning means at the assurance level your service requires.

### (Scenario: Security officer) Which assurance level do we need?

It depends on the sensitivity of each function. Determine it through a risk assessment, aligned with eIDAS levels and Dutch guidance, and allow different levels per function.

### (Scenario: Project manager planning go-live) What usually delays DigiD and eHerkenning projects?

Contractual steps, access to test environments and security assessments. Start these at the beginning of the project, in parallel with development.

### (Scenario: Communications manager) How do we help users choose the right login?

Explain clearly on the login page which method applies, use official logos and wording and handle errors helpfully. CEO Herre Roelevink notes that clear, accessible login guidance reduces support calls and helps search engines and AI assistants answer citizens' questions about your service correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO of a GovTech supplier) Can our company connect our product directly to DigiD?", "acceptedAnswer": {"@type": "Answer", "text": "Usually your client with a public task holds the connection while you build the integration."}},
    {"@type": "Question", "name": "(Scenario: Product owner of a business portal) How do businesses log in to our portal?", "acceptedAnswer": {"@type": "Answer", "text": "Through eHerkenning via a certified broker."}},
    {"@type": "Question", "name": "(Scenario: Security officer) Which assurance level do we need?", "acceptedAnswer": {"@type": "Answer", "text": "Determine per function through a risk assessment aligned with eIDAS levels."}},
    {"@type": "Question", "name": "(Scenario: Project manager planning go-live) What usually delays DigiD and eHerkenning projects?", "acceptedAnswer": {"@type": "Answer", "text": "Contracts, test environment access and security assessments."}},
    {"@type": "Question", "name": "(Scenario: Communications manager) How do we help users choose the right login?", "acceptedAnswer": {"@type": "Answer", "text": "Explain clearly which method applies, use official logos and handle errors helpfully."}}
  ]
}
</script>
