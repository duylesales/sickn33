---
title: "AFAS Profit Integration: Connecting HR, Payroll, Finance and Custom Applications Through Connectors"
keywords: "afas profit integration, afas koppeling, afas getconnector updateconnector, afas rest api, hr system integration netherlands"
buyer_stage: "Consideration"
target_persona: "IT Manager / HR Systems Owner"
---

# AFAS Profit Integration: Connecting HR, Payroll, Finance and Custom Applications Through Connectors

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "AFAS Profit Integration: Connecting HR, Payroll, Finance and Custom Applications Through Connectors",
  "description": "A practical guide to integrating AFAS Profit with custom applications and other systems: typical integration scenarios, the connector model with GetConnectors and UpdateConnectors, the REST API and token authentication, designing GetConnectors, writing data safely, employee lifecycle and identity provisioning, finance and project integrations, error handling, performance, privacy of HR data, testing, an integration architecture, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-03",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/afas-profit-integration"},
  "about": [{"@type": "SoftwareApplication", "name": "AFAS Profit"}, {"@type": "Thing", "name": "System integration"}],
  "citation": [
    {"@type": "CreativeWork", "name": "AFAS Profit documentation", "url": "https://docs.afas.help/profit/en/"},
    {"@type": "CreativeWork", "name": "AFAS Help: App connector and REST API", "url": "https://help.afas.nl/help/NL/SE/App_Cnr_Rest_Api.htm"},
    {"@type": "CreativeWork", "name": "AFAS documentation portal", "url": "https://docs.afas.help/"},
    {"@type": "CreativeWork", "name": "OWASP Secrets Management Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html"},
    {"@type": "CreativeWork", "name": "GDPR Article 5: Principles", "url": "https://gdpr-info.eu/art-5-gdpr/"},
    {"@type": "CreativeWork", "name": "Enterprise Integration Patterns", "url": "https://www.enterpriseintegrationpatterns.com/"}
  ]
}
</script>

In many Dutch organisations, AFAS Profit is where the company's people live. New employees are entered there by HR, contracts and salaries are managed there, cost centres and managers are maintained there, and often the financial administration and project accounting run in the same system. Yet the rest of the IT landscape needs that information too. The identity provider needs to create accounts on day one. The planning tool needs to know who works where. The custom project application needs employees, cost centres and hour rates. The data warehouse needs headcount and absence data. Without integration, HR or IT copy data by hand, accounts are created late and leavers keep access for weeks.

AFAS Profit offers a well-defined integration model based on connectors that expose data for reading and accept data for writing through APIs. Used well, it makes AFAS the reliable source for people, organisation and finance data across the organisation. This guide explains how AFAS integrations work, which scenarios are common and how to design them so they are secure, maintainable and respectful of sensitive HR data.

## Key Takeaways

- **AFAS Profit integrates through connectors**: GetConnectors to read data, UpdateConnectors to write data.
- **Access is configured through app connectors** with tokens, scoped to the connectors an integration needs.
- **Design GetConnectors deliberately**: only the fields needed, with filters, to protect privacy and performance.
- **AFAS is usually the source of truth** for employees, organisational units and often finance; other systems consume.
- **Employee lifecycle integration** with identity and access management is one of the highest-value scenarios.
- **HR data is sensitive**: apply data minimisation, secure token storage and logging.
- **Build integrations with monitoring and reconciliation**, not as silent scheduled scripts.

## Typical Integration Scenarios

| Scenario | Direction | Data |
| --- | --- | --- |
| Identity provisioning | AFAS to identity provider | Joiners, movers, leavers, functions, managers, departments |
| Planning and scheduling | AFAS to planning tool | Employees, contracts, hours, locations, absences |
| Custom applications | AFAS to app, sometimes back | Employees, cost centres, projects, rates |
| Time registration | App to AFAS | Hours per project and cost centre |
| Expense or purchase workflows | App to AFAS | Expense claims, purchase invoices |
| Sales and invoicing | CRM or webshop to AFAS | Debtors, sales orders, invoices |
| Reporting | AFAS to data warehouse | Headcount, absence, finance data |
| Recruitment | Recruitment system to AFAS | New hires with contract data |

## The Connector Model

According to AFAS documentation, Profit exposes data through connectors:

- **GetConnectors** are defined queries on Profit data, configured in Profit with the fields, filters and sorting they return. External systems call them to read data.
- **UpdateConnectors** accept data to create or update records in Profit, such as employees, debtors, journal entries or hours, applying Profit's business logic and validation.
- **App connectors** bundle the GetConnectors and UpdateConnectors that an external application may use, and are linked to a user and token that the application uses to authenticate.

This model gives AFAS administrators control: they decide which data an integration can see and change, by configuring the app connector, rather than giving external systems broad database access.

## The REST API and Authentication

AFAS provides a REST interface for connectors, described in the AFAS help pages on app connectors and the REST API. Integrations authenticate with a token associated with the app connector and call GetConnectors with parameters such as filters, skip and take for paging, and UpdateConnectors with structured payloads. Practical points:

- **Each environment** (production, test) has its own address and tokens.
- **Tokens are credentials**: store them in a secrets manager, never in code or configuration files in repositories, following guidance such as the OWASP Secrets Management Cheat Sheet.
- **One app connector per integration** makes permissions and auditing clear and allows revoking access for one integration without affecting others.
- **Use paging and filters** for large data sets instead of retrieving everything.

## Designing GetConnectors

GetConnectors are where most integration quality is decided:

- **Select only the fields an integration needs.** An identity provisioning integration needs name, employee number, function, department, manager, start and end dates; it does not need salary or bank details.
- **Filter appropriately**, for example only active employees or employees with an end date in the future.
- **Include identifiers** that remain stable, such as employee numbers, rather than names.
- **Include modification dates** where available, so integrations can process changes incrementally.
- **Document** each GetConnector's purpose, fields and consumers.
- **Version carefully**: changing a GetConnector used by several integrations can break them; create new versions when needed.

Data minimisation is not only good practice but a GDPR principle, as Article 5 makes clear: personal data should be adequate, relevant and limited to what is necessary.

## Writing Data With UpdateConnectors

Writing to AFAS requires more care than reading:

- **Use UpdateConnectors** rather than any other route, so Profit's validation and business rules apply.
- **Validate data before sending**, to avoid partial or rejected updates.
- **Handle responses**: successful updates, validation errors and technical errors must be logged and handled.
- **Make operations idempotent**, for example by checking whether a record already exists before inserting, to avoid duplicates on retries.
- **Respect periods and statuses**, such as closed financial periods or approved hours.
- **Coordinate with AFAS administrators**, because changes in Profit configuration can affect what UpdateConnectors accept.

## Employee Lifecycle and Identity Provisioning

One of the most valuable integrations connects AFAS to the identity and access management landscape:

- **Joiners**: when HR enters a new employee with a start date, the integration creates accounts in the identity provider before the first working day, assigns groups based on function and department and notifies the manager.
- **Movers**: changes in function, department or manager update group memberships and access rights.
- **Leavers**: when an end date is reached, accounts are disabled, access is revoked and devices are scheduled for return.

Identity platforms often support HR-driven provisioning through connectors or custom integrations. Define rules carefully, including contractors and temporary staff who may not be in AFAS, and handle exceptions such as rehires and future-dated changes. Timely deprovisioning is a security control that auditors and NIS2-aligned security policies care about.

Mapping functions and departments to access rights deserves particular attention. Start with a small set of role-based groups that cover the majority of employees, maintained in a rules table that HR and IT can review together, and handle exceptions through requests with approvals rather than by adding ever more rules. Review the mapping periodically with department heads, because organisations change faster than access models. Record why each rule exists, so later reviewers understand, for example, that a certain clinical role needs access to a specific application because of a regulatory requirement. A clear mapping makes provisioning predictable and simplifies access reviews.

## Finance and Project Integrations

Organisations using AFAS for finance integrate:

- **Debtors and sales invoices** from CRM, webshop or custom order systems.
- **Purchase invoices** from procurement or invoice scanning solutions.
- **Journal entries** from operational systems, such as payment settlements.
- **Projects and hours** between project management tools or custom apps and AFAS project accounting.
- **Cost centres and dimensions** from AFAS to operational systems for consistent coding.

The same principles as other financial integrations apply: clear ownership of each data element, consistent VAT and ledger mapping, error handling for closed periods and regular reconciliation. For hours registered in custom applications and posted to AFAS projects, agree on when hours are final, how corrections after approval are handled and how rejected entries are communicated back to employees, because hour registration touches both payroll and customer invoicing.

## Error Handling and Monitoring

Silent integration failures cause real damage: a new employee without an account on day one, or a leaver who keeps access. Build visibility:

- **Log every run and every record** processed, with outcome.
- **Classify errors**: temporary (retry automatically) versus functional (route to HR or finance with a clear message).
- **Alert** on failed runs, unusually large or small change volumes and authentication failures.
- **Dashboards** for HR and IT showing pending joiners and leavers and their provisioning status.
- **Reconciliation**: periodically compare active employees in AFAS with active accounts in the identity provider and other systems, and report differences.

## Performance

- **Incremental synchronisation** based on modification dates instead of full exports, with a periodic full comparison.
- **Paging** for large GetConnectors.
- **Scheduling** heavy reads outside business peaks, such as payroll processing days.
- **Caching reference data** such as departments and cost centres, refreshed on a schedule.

## Privacy and Security of HR Data

HR data includes some of the most sensitive personal data an organisation holds. Integrations must:

- **Minimise data** per integration.
- **Encrypt data in transit and at rest** in intermediate stores.
- **Limit access** to integration logs, which may contain personal data, and mask sensitive fields.
- **Define retention** for logs and intermediate data.
- **Document processing** in the records of processing activities and data processing agreements with integration partners.
- **Review app connectors** periodically, removing unused ones.

## Organisational Structure and Reporting Lines

Many downstream systems need more than a list of employees: they need the organisation. Approval workflows in expense tools, access rights based on department, planning per team and dashboards per business unit all depend on reliable organisational units, cost centres and manager relationships. Expose these through dedicated GetConnectors and keep the mapping between AFAS organisational units and structures in other systems explicit and documented. Reorganisations are a classic source of integration problems, because many records change at once and effective dates matter. Test reorganisation scenarios before they happen, agree with HR on how future-dated changes are entered and plan for a peak in changes when a new structure takes effect.

## Contractors, Interns and People Outside AFAS

Not everyone who needs access is in AFAS. Contractors, temporary staff from agencies, interns and partner staff may be managed elsewhere or not at all. If identity provisioning relies only on AFAS, these people either receive accounts manually, without lifecycle control, or are added to AFAS with incomplete data. Decide deliberately: register external workers in AFAS with a specific employment type, maintain them in a separate source such as a vendor management system that also feeds identity provisioning, or manage them in the identity platform with mandatory sponsors and expiry dates. Whatever the choice, every account should have an owner and an end date, and expiring accounts should trigger a reminder to the sponsor before access is removed.

## Change Management for Connectors

AFAS environments evolve: new fields are added, organisational structures change, AFAS releases new versions and administrators adjust configuration. Integrations break when GetConnectors or UpdateConnectors change without coordination. Treat connector definitions as part of the integration's contract. Record which integrations use which connectors, require a short impact check before changing them, test changes in the AFAS test environment with the integration running against it, and schedule changes outside critical periods such as payroll runs and month-end close.

## Integration Architecture

Options:

- **Direct integration** from each consuming application to AFAS, simple for a few integrations.
- **Central integration layer or iPaaS** that reads from AFAS once and distributes data to multiple systems, with common mapping, logging and monitoring.
- **Event-style processing** where the integration layer detects changes and publishes events, such as "employee started" or "employee left", to subscribing systems.

As the number of consumers grows, a central layer reduces load on AFAS, ensures consistent data across systems and simplifies governance. Patterns such as content-based routing and message translation, described in Enterprise Integration Patterns, apply directly.

## Testing

- **Use an AFAS test environment** with representative data, anonymised where possible.
- **Test lifecycle scenarios**: new hire, future start date, department change, manager change, leaver, rehire, contractor.
- **Test finance scenarios**: invoices with various VAT codes, closed periods, credit notes.
- **Test error handling**: invalid data, expired tokens, unavailable environment.
- **Test volume**: a full sync of all employees and a large batch of transactions.

## A Worked Example: Day-One Accounts for Every Hire

A healthcare organisation with several thousand employees enters all hires and contract changes in AFAS, but accounts in the identity provider and access to clinical applications are requested by email, often too late. The new integration uses a dedicated app connector with two GetConnectors: one for employees with relevant organisational fields and dates, another for organisational units and managers. An integration service reads changes several times a day, maps functions and departments to access groups through a rules table maintained by IT and HR, and creates or updates accounts in the identity provider. New employees with a future start date receive accounts a few days before they start, activated on the start date. Leavers are disabled at the end of their last working day. A dashboard shows upcoming joiners and leavers with provisioning status, and a weekly reconciliation report lists accounts without a matching active employee. Access for new staff is ready on day one, and auditors receive evidence of timely deprovisioning.

## Common Mistakes

- One broad GetConnector with all employee data used by every integration.
- Tokens stored in scripts or shared between integrations.
- Full exports every night instead of incremental changes.
- No handling of future-dated changes and rehires.
- Writing to AFAS without handling validation errors.
- No reconciliation, so drift between systems goes unnoticed.
- Integration logs containing sensitive HR data without access controls.
- Ignoring contractors and other people outside AFAS who still need accounts.
- Changing connectors in production without checking which integrations depend on them.
- Testing only simple cases, so the first reorganisation breaks access rights.

AFAS is a solid foundation for people and finance data. Integrations that respect its connector model, minimise data, monitor every run and reconcile regularly turn that foundation into a reliable source for the entire IT landscape.

## Self-Service Portals and Custom Front-Ends

Some organisations want employees or managers to interact with AFAS data through their own portals or apps, for example a field worker app that shows schedules and lets staff submit hours or leave requests, or a manager dashboard combining AFAS data with operational metrics. AFAS offers its own portals and mobile app, which cover many standard needs. Custom front-ends make sense when the process combines AFAS data with other systems or requires a tailored experience. Build them on the same connector principles: dedicated GetConnectors for display, UpdateConnectors for submissions, workflows in AFAS where approvals must remain auditable there, and authentication through the organisation's identity provider rather than separate passwords.

## Ownership and Support

Assign clear ownership for each integration: a business owner in HR or finance who decides on rules and data, a technical owner who maintains the code and monitoring, and an AFAS administrator responsible for connector configuration. Document contacts, runbooks for common failures such as expired tokens and the procedure for urgent changes. Integrations with HR data often run quietly for years; clear ownership ensures someone notices when they stop. Review the list of integrations, owners and app connectors once a year, ideally as part of the access review cycle.

## How Manifera Builds AFAS Integrations

Manifera builds integrations between AFAS Profit and identity providers, planning tools, custom applications, CRM, webshops and data platforms, using dedicated app connectors, minimal GetConnectors, robust UpdateConnector handling, monitoring and reconciliation. We work with your AFAS administrators and HR and finance teams to define ownership and rules. Our integration engineers in Ho Chi Minh City build and maintain the integrations, and our Amsterdam office at Herengracht 420 coordinates with your stakeholders. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: IT manager) How do external applications access AFAS data?

Through connectors exposed via an app connector and token: GetConnectors to read configured data and UpdateConnectors to write, using the AFAS REST interface.

### (Scenario: HR systems owner) How do we limit which HR data integrations can see?

Create dedicated GetConnectors with only the fields each integration needs, bundle them in a separate app connector per integration and review them periodically.

### (Scenario: Security officer) Can AFAS drive account provisioning and deprovisioning?

Yes. An integration can create, update and disable accounts in the identity provider based on joiner, mover and leaver data from AFAS, with reconciliation to catch exceptions.

### (Scenario: Finance controller) Can our custom order system post invoices to AFAS?

Yes, through UpdateConnectors for debtors and sales invoices, with mapping of VAT codes and ledgers, error handling for closed periods and regular reconciliation.

### (Scenario: Marketing manager) Does HR integration affect employer branding?

Indirectly: smooth onboarding, with accounts and equipment ready on day one, shapes how new employees talk about the company. CEO Herre Roelevink notes that positive employee experiences increasingly show up in reviews and in what AI assistants say about employers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: IT manager) How do external applications access AFAS data?", "acceptedAnswer": {"@type": "Answer", "text": "Through GetConnectors and UpdateConnectors exposed via an app connector and token."}},
    {"@type": "Question", "name": "(Scenario: HR systems owner) How do we limit which HR data integrations can see?", "acceptedAnswer": {"@type": "Answer", "text": "Dedicated minimal GetConnectors and a separate app connector per integration."}},
    {"@type": "Question", "name": "(Scenario: Security officer) Can AFAS drive account provisioning and deprovisioning?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, based on joiner, mover and leaver data with reconciliation."}},
    {"@type": "Question", "name": "(Scenario: Finance controller) Can our custom order system post invoices to AFAS?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, via UpdateConnectors with mapping, error handling and reconciliation."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Does HR integration affect employer branding?", "acceptedAnswer": {"@type": "Answer", "text": "Indirectly, through smooth onboarding experiences."}}
  ]
}
</script>
