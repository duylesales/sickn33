---
title: "SAP S/4HANA Integration: Connecting Custom Applications With OData, Events and a Clean Core"
keywords: "sap s4hana integration, sap odata api integration, sap btp integration suite, clean core sap extension, sap integration partner"
buyer_stage: "Consideration"
target_persona: "Enterprise Architect / IT Manager"
---

# SAP S/4HANA Integration: Connecting Custom Applications With OData, Events and a Clean Core

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SAP S/4HANA Integration: Connecting Custom Applications With OData, Events and a Clean Core",
  "description": "A practical guide to SAP S/4HANA integration for custom applications: the clean core principle, deployment options, integration technologies (OData APIs, SOAP, IDocs, BAPIs, events), the SAP Business Accelerator Hub, middleware choices including SAP BTP Integration Suite, authentication, master data, performance, error handling, testing, the ECC to S/4HANA transition and governance.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-05",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/sap-s4hana-integration"},
  "about": [{"@type": "SoftwareApplication", "name": "SAP S/4HANA"}, {"@type": "Thing", "name": "Enterprise integration"}],
  "citation": [
    {"@type": "CreativeWork", "name": "SAP Business Accelerator Hub", "url": "https://api.sap.com/"},
    {"@type": "CreativeWork", "name": "SAP Help: SAP Business Technology Platform", "url": "https://help.sap.com/docs/btp"},
    {"@type": "CreativeWork", "name": "SAP News: SAP S/4HANA maintenance until 2040", "url": "https://news.sap.com/2020/02/sap-s4hana-maintenance-2040-clarity-choice-sap-business-suite-7/"},
    {"@type": "CreativeWork", "name": "OData protocol", "url": "https://www.odata.org/"},
    {"@type": "CreativeWork", "name": "Enterprise Integration Patterns", "url": "https://www.enterpriseintegrationpatterns.com/"}
  ]
}
</script>

Large enterprises have SAP teams, integration competence centres and architecture boards. Mid-sized companies running SAP often have none of these. They may have a small internal SAP team, an implementation partner on call and a growing number of applications that need SAP data: a customer portal, a field service app, a webshop, a planning tool built by an external developer. Each new connection is negotiated separately, built differently and documented poorly. After a few years the SAP system sits in the middle of a web of custom interfaces that nobody dares to touch, which is exactly the situation SAP's own "clean core" strategy tries to prevent.

This guide is written for organisations that need to connect custom software to SAP S/4HANA in a way that is reliable, secure and compatible with future upgrades. It explains the main integration technologies, when to use middleware, how to handle authentication and master data, and how to plan integrations around the transition from SAP ECC to S/4HANA.

## Key Takeaways

- **Keep the core clean.** Build custom functionality outside SAP where possible and integrate through released, stable APIs.
- **Prefer released OData and SOAP APIs** listed in the SAP Business Accelerator Hub over custom function modules and direct table access.
- **Use events** for near-instant reactions to business changes, and APIs for queries and commands.
- **Middleware pays off** when several systems integrate with SAP; point-to-point connections multiply complexity.
- **Master data ownership** must be explicit: SAP usually owns customers, materials and pricing, and other systems must respect that.
- **Plan integrations with the S/4HANA transition in mind**, because ECC-era interfaces often need rework.

## The Clean Core Principle

SAP encourages customers to keep the S/4HANA core as close to standard as possible. Instead of modifying SAP code or building large custom developments inside the ERP, extensions should use released APIs and extension points, and side-by-side extensions should run on separate platforms. The benefits are practical: upgrades become faster and cheaper, standard innovations can be adopted more easily, and the risk of custom code breaking during updates falls.

For integration this means:

- **Use released APIs** rather than accessing internal tables or unreleased function modules.
- **Build custom applications outside SAP**, on SAP BTP or on any cloud platform, communicating through APIs.
- **Use in-app extensibility** carefully for small adaptations such as custom fields, which can then be exposed through APIs.
- **Avoid custom interfaces** that depend on internal SAP structures likely to change.

## Deployment Options and Their Integration Impact

SAP S/4HANA comes in several deployment models, which affect integration options:

| Deployment | Characteristics | Integration implications |
| --- | --- | --- |
| On-premise | Customer-managed, full flexibility | Wide range of interfaces, including classic RFC and IDoc; responsibility for clean core lies with customer |
| Private cloud | SAP-managed infrastructure, customer-specific system | Similar to on-premise, with stronger push towards clean core |
| Public cloud | Multi-tenant SaaS, frequent updates | Integration only through released APIs and communication arrangements |

In the public cloud edition, integrations are configured through communication scenarios and arrangements that define which APIs an external system may use and how it authenticates. This enforces clean core by design.

## Integration Technologies

S/4HANA offers several integration technologies. Choosing the right one per use case is the most important design decision.

### OData APIs

OData services, based on the OData protocol, are the primary API style for S/4HANA. They provide RESTful access to business objects such as business partners, sales orders, materials, purchase orders and invoices. Released OData APIs are listed in the SAP Business Accelerator Hub, with documentation, data models and sandbox environments. OData supports filtering, selecting fields, expanding related entities and paging, which helps keep integrations efficient.

### SOAP Services

Some business processes are exposed through SOAP web services, particularly for asynchronous scenarios and older interfaces. Many remain relevant and are also listed in the Business Accelerator Hub.

### IDocs

Intermediate documents have been used for decades to exchange business documents such as orders, deliveries and invoices between SAP and other systems or partners. They remain common in EDI scenarios and existing landscapes, especially on-premise. New integrations generally favour APIs and events, but IDocs are still a valid choice where partners or middleware expect them.

### BAPIs and RFC

Business application programming interfaces and remote function calls allow external systems to call SAP functions directly. They are widely used in ECC-era integrations. In S/4HANA on-premise they still work, but clean core guidance favours released APIs, and RFC-based integrations depend on network connectivity that is harder to manage in cloud scenarios.

### Business Events

S/4HANA can publish business events when objects change, such as a sales order created or a business partner changed. Events are delivered through an event broker and allow subscribers to react quickly without polling. A typical pattern combines events with APIs: the event signals that something changed, and the subscriber calls the API to retrieve full details.

| Technology | Best for | Watch out for |
| --- | --- | --- |
| OData API | Reading and writing business objects from custom apps | Paging and performance on large data sets |
| SOAP service | Specific processes, asynchronous messages | Heavier payloads, tooling |
| IDoc | Document exchange, EDI, existing landscapes | Monitoring and mapping complexity |
| BAPI/RFC | Legacy integrations on-premise | Clean core, connectivity |
| Business events | Near-instant notification of changes | Delivery guarantees, need for follow-up calls |

## The SAP Business Accelerator Hub

The SAP Business Accelerator Hub, formerly known as API Business Hub, catalogues SAP's released APIs, events and integration content. For each API it shows the operations, data model, authentication methods and often a sandbox for testing. Before designing an integration, check the hub for:

- **Released APIs** for the business objects involved.
- **Events** published for those objects.
- **Prebuilt integration content** for common scenarios.
- **Deprecation information**, so you do not build on APIs scheduled for replacement.

Building on released APIs is the single best investment in long-term maintainability.

## Middleware: When and Which

Point-to-point integrations between SAP and each custom application work for one or two connections. As the number grows, middleware brings structure:

- **Central mapping and routing**, so each application does not need to understand SAP's data model.
- **Monitoring and error handling** in one place.
- **Security**: one controlled entry point to SAP instead of many.
- **Reuse** of integrations across applications.

Options include SAP BTP Integration Suite, which offers prebuilt content for SAP scenarios and connectivity to on-premise systems through the Cloud Connector, and general integration platforms or custom integration services. The choice depends on your landscape: SAP-heavy organisations often benefit from SAP's own tooling, while organisations with diverse systems may prefer a vendor-neutral platform or a custom integration layer built with standard technologies.

## Side-by-Side Extensions

Custom applications that extend SAP processes, such as a portal for customers to check order status or a mobile app for maintenance technicians, are best built as side-by-side extensions. They run outside SAP, own their user interface and specific logic and use SAP as the system of record through APIs. They can be built on SAP BTP with SAP's development frameworks, or on any cloud platform using standard languages such as Java, .NET, Node.js or Python.

Benefits include independent release cycles, freedom in technology choice and user experience, and protection of the SAP core. The trade-off is that the integration layer must be designed carefully for performance and consistency.

## Authentication and Security

SAP integrations require careful security design:

- **Technical users or communication users** with minimal authorisations for each integration, never personal user accounts.
- **OAuth 2.0** where supported, particularly for cloud scenarios, or certificate-based authentication.
- **Principal propagation** when the end user's identity must be passed to SAP for authorisation checks, for example in employee self-service apps.
- **Network security**: no direct exposure of SAP systems to the internet; use API gateways, the Cloud Connector or VPN connections.
- **Auditing** of integration access and data changes.

Authorisations deserve special attention. Integration users often receive broad roles to "make it work", creating significant risk. Define roles that allow only the required APIs and objects.

## Master Data and Ownership

In most SAP landscapes, SAP is the master for customers and vendors (business partners), materials, prices and financial data. Custom applications must respect this:

- **Read master data from SAP** and cache it where needed for performance.
- **Create or change master data through SAP APIs** with SAP's validation, not in the custom application's own database.
- **Synchronise changes** through events or periodic delta loads.
- **Map identifiers carefully**, storing SAP keys in custom applications.

Where other systems are master for certain data, such as a CRM for prospects or a PIM for marketing product content, document this explicitly and design flows accordingly.

## Performance and Volume

SAP APIs are designed for business transactions, not for mass data extraction. Practical guidance:

- **Request only needed fields** and use filters.
- **Page through large result sets** and avoid unbounded queries.
- **Cache reference data** such as material groups, plants and payment terms.
- **Use asynchronous patterns** for bulk updates.
- **For analytics**, use dedicated data extraction and replication tools rather than transactional APIs.

Load-test integrations with realistic volumes, particularly for processes with peaks such as month-end or seasonal order spikes.

## Error Handling and Monitoring

Integration failures with SAP often surface as business errors: a sales order rejected because of a credit block, a material not maintained for a sales organisation, a closed posting period. Design for these:

- **Distinguish technical and business errors**, retrying the first automatically and routing the second to responsible users.
- **Return meaningful messages** to custom applications, translating SAP error messages into language users understand.
- **Monitor message flows centrally**, with alerts for failures and backlogs.
- **Reconcile** key flows periodically, such as orders created in a portal versus orders in SAP.

## Testing SAP Integrations

Testing requires SAP test systems with realistic configuration and data. Plan for:

- **Integration test environments** connected to SAP quality systems, with test data for each scenario.
- **Contract tests** that verify assumptions about API behaviour.
- **End-to-end tests** of business processes across systems.
- **Regression tests** after SAP updates, support packages or upgrades.

Coordinating test windows with the SAP team is often a bottleneck. Agree on environments, data refresh cycles and contacts early.

## The ECC to S/4HANA Transition

SAP announced in 2020 that mainstream maintenance for SAP Business Suite 7, including ECC, would run until the end of 2027, with optional extended maintenance until 2030, as described on SAP News. Many mid-sized companies are therefore in the middle of or planning their transition to S/4HANA.

Integrations are a significant part of this transition:

- **Inventory all interfaces** of the current ECC system: technology, partners, frequency, volume and owner.
- **Identify interfaces that rely on custom code or tables** that change in S/4HANA, for example due to the business partner model or simplified data structures.
- **Replace legacy interfaces with released APIs** where possible.
- **Introduce middleware** if the number of interfaces justifies it.
- **Test every interface** in the new landscape before cut-over.

The transition is an opportunity to modernise the integration landscape. Rebuilding old point-to-point interfaces one-to-one on the new system carries forward technical debt that the clean core strategy aims to remove.

## Licensing: Check Before You Connect

Integrations with SAP can have licensing implications that are easy to overlook. SAP's licensing rules address situations where external systems or users access SAP data or create documents in SAP indirectly, for example a webshop creating sales orders or a portal letting customers view invoices. Depending on your contract, such access may be licensed per user, per document or through other metrics. Before designing a portal or integration that creates large volumes of documents in SAP, clarify the licensing impact with your SAP account manager or licensing advisor. It is far better to include this in the business case upfront than to discover it during a licence audit.

## A Worked Example: A Field Service App on Top of S/4HANA

Imagine an installation company running S/4HANA for service orders, materials and billing. Its technicians currently receive work orders on paper and report hours and materials by phone. The company wants a mobile app.

A clean core design would look like this. Service orders remain in SAP, created by planners as today. An integration service subscribes to service order events and retrieves order details through released APIs, storing a technician-friendly version in the app's own backend. Technicians use the mobile app offline on site, recording hours, materials used, photos and customer signatures. When the app syncs, the integration service validates the data and posts confirmations and material consumption to SAP through released APIs, with business errors such as unknown materials routed to the planning team. Billing remains in SAP.

The result: SAP stays standard, the app can evolve weekly without SAP transports, technicians get an interface designed for their work, and the company keeps one system of record for financial data. The same pattern applies to customer portals, sales apps and partner integrations.

## Data for Analytics and Reporting

A frequent request is to use SAP data in dashboards, data warehouses or AI projects. Pulling large data sets through transactional OData APIs is slow and puts load on the production system. Use dedicated approaches instead: SAP's data replication and extraction tools, CDS-based extraction for analytical scenarios, or data platforms that support SAP sources. Define which data is replicated, how often and with which access controls, especially for personal data. Separating analytical data flows from transactional integrations keeps both reliable.

## Governance for SAP Integrations

Mid-sized companies benefit from lightweight governance:

- **An integration inventory** listing every interface, its owner, technology and documentation.
- **Integration standards**: preferred technologies, naming, security and error handling.
- **Design reviews** for new integrations, involving both SAP and application teams.
- **Release coordination** between SAP updates and custom application releases.
- **Clear support responsibilities** for each interface.

## A Typical Integration Project

A project connecting a new custom application to SAP S/4HANA usually runs through:

1. **Requirements and process analysis** with business and SAP experts.
2. **API discovery** in the Business Accelerator Hub and existing landscape.
3. **Integration design**: technologies, middleware, data ownership, security and error handling.
4. **Build** of the custom application and integration components.
5. **Testing** in SAP quality systems.
6. **Cut-over and hypercare**, with monitoring of flows.
7. **Handover** to support with documentation.

## Common Mistakes

- Reading SAP tables directly instead of using released APIs.
- Using personal or overly privileged users for integrations.
- Building every new interface point to point.
- Treating SAP error messages as technical failures.
- Rebuilding ECC interfaces one-to-one during the S/4HANA transition.
- No coordination between SAP updates and application releases.
- Ignoring licensing implications of external systems creating documents in SAP.
- Letting each project team choose its own integration technology, so the landscape ends up with five ways of doing the same thing.

The underlying lesson is that SAP integration is an architectural capability, not a series of one-off projects. Investing early in standards, a small integration layer and clear ownership costs little compared with untangling dozens of undocumented interfaces later.

## How Manifera Supports SAP Integrations

Manifera builds side-by-side applications and integration services that connect to SAP S/4HANA and ECC through released APIs, events and middleware, following clean core principles. We work alongside your SAP team or implementation partner, focusing on the custom applications, portals and mobile apps that extend SAP processes. Our Amsterdam office at Herengracht 420 coordinates with your architecture and SAP stakeholders, while our engineering hub in Ho Chi Minh City builds and maintains the solutions. Since 2014 we have delivered more than 160 projects for over 120 clients. Talk to one of our senior architects about your integration landscape, or explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Enterprise architect setting standards) Which integration technology should we use for new SAP interfaces?

Prefer released OData or SOAP APIs from the SAP Business Accelerator Hub for queries and commands, and business events for change notifications. Use IDocs where partners or existing middleware require them.

### (Scenario: IT manager with many interfaces) When does middleware make sense?

When several applications integrate with SAP, or when you need central monitoring, mapping and security. For one or two simple integrations, a well-designed direct connection can be sufficient.

### (Scenario: CIO planning the S/4HANA move) What happens to our existing interfaces during the transition?

Each must be inventoried and assessed. Interfaces relying on custom code or changed data structures need rework. Use the transition to replace legacy interfaces with released APIs.

### (Scenario: Product owner of a customer portal) Should we build the portal inside SAP or outside?

Usually outside, as a side-by-side extension that uses SAP APIs. This keeps the core clean and gives you freedom in user experience and release timing.

### (Scenario: Marketing team publishing product data) Can SAP data feed our website directly?

It can through an integration layer that caches and publishes data, rather than exposing SAP directly. CEO Herre Roelevink stresses that accurate, structured product information published consistently helps both customers and AI search tools trust your content.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Enterprise architect setting standards) Which integration technology should we use for new SAP interfaces?", "acceptedAnswer": {"@type": "Answer", "text": "Released OData or SOAP APIs for queries and commands, business events for change notifications, IDocs where required."}},
    {"@type": "Question", "name": "(Scenario: IT manager with many interfaces) When does middleware make sense?", "acceptedAnswer": {"@type": "Answer", "text": "When several applications integrate with SAP or central monitoring, mapping and security are needed."}},
    {"@type": "Question", "name": "(Scenario: CIO planning the S/4HANA move) What happens to our existing interfaces during the transition?", "acceptedAnswer": {"@type": "Answer", "text": "Inventory and assess each; rework those relying on custom code and move to released APIs."}},
    {"@type": "Question", "name": "(Scenario: Product owner of a customer portal) Should we build the portal inside SAP or outside?", "acceptedAnswer": {"@type": "Answer", "text": "Usually outside as a side-by-side extension using SAP APIs."}},
    {"@type": "Question", "name": "(Scenario: Marketing team publishing product data) Can SAP data feed our website directly?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through an integration layer that caches and publishes data rather than exposing SAP."}}
  ]
}
</script>
