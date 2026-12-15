---
title: "Lotus Notes Migration: How to Move Notes and Domino Applications to a Modern Platform"
keywords: "lotus notes migration, domino application migration, notes database migration, lotus notes to sharepoint, lotus notes replacement"
buyer_stage: "Consideration"
target_persona: "IT Manager / Head of Applications of an Organisation Still Running Lotus Notes Databases"
---

# Lotus Notes Migration: How to Move Notes and Domino Applications to a Modern Platform

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Lotus Notes Migration: How to Move Notes and Domino Applications to a Modern Platform",
  "description": "A practical guide to Lotus Notes migration: why organisations still run Notes and Domino applications, how to inventory and classify databases, the target options of staying on HCL Domino, moving to Microsoft 365 with SharePoint and Power Apps or rebuilding as custom web applications, migrating documents, rich text, attachments, access control and workflows, testing, rollout and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-05",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/lotus-notes-migration"},
  "about": [{"@type": "Thing", "name": "Lotus Notes"}, {"@type": "Thing", "name": "HCL Domino"}, {"@type": "Thing", "name": "Application migration"}],
  "citation": [
    {"@type": "CreativeWork", "name": "HCL Domino", "url": "https://www.hcl-software.com/domino"},
    {"@type": "CreativeWork", "name": "HCL Domino documentation", "url": "https://help.hcl-software.com/domino/welcome/index.html"},
    {"@type": "CreativeWork", "name": "What is Power Apps?", "url": "https://learn.microsoft.com/en-us/power-apps/powerapps-overview"},
    {"@type": "CreativeWork", "name": "Introduction to SharePoint and OneDrive in Microsoft 365", "url": "https://learn.microsoft.com/en-us/sharepoint/introduction"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Strangler Fig Application", "url": "https://martinfowler.com/bliki/StranglerFigApplication.html"}
  ]
}
</script>

A Dutch engineering firm moved its email to Microsoft 365 years ago, but the Domino server is still running. On it live more than two hundred Notes databases: project archives, a quality manual with approval workflows, a contract register, an equipment loan system, a complaints database built by a long-departed colleague and dozens of discussion databases nobody remembers. The only administrator who understands the environment will retire next year. The IT manager knows the firm cannot simply switch the server off, but does not know where to start.

This situation is common. Lotus Notes, now developed as HCL Notes and HCL Domino, was the collaboration and application platform of choice for many organisations in the 1990s and 2000s. Email often moved first; applications stayed behind because they contain business logic, workflows, access rules and years of documents. This guide explains how to plan and execute a Lotus Notes migration without losing information or disrupting the business.

## Key Takeaways

- **Domino is still a living product**: HCL continues to develop Domino, including the low-code Domino Leap, so staying is a legitimate option for some applications.
- **Most environments are smaller than they look**: many databases are unused, duplicates or archives, and can be retired or archived rather than migrated.
- **Classify before choosing targets**: document libraries, simple forms, workflow applications and complex business applications each need a different approach.
- **Common targets are Microsoft 365 and custom applications**: SharePoint for documents and lists, Power Apps for simple business apps, and custom web applications for complex logic.
- **Data migration is the hidden effort**: rich text, attachments, document histories, readers and authors fields all need careful mapping.
- **Access control must be redesigned**, not copied, because the Notes security model differs fundamentally from modern platforms.
- **Migrate in waves**, starting with simple, high-value databases, and keep a read-only archive for history.

## Why Notes Applications Are Hard to Leave

Notes made it easy for business users and power users to create applications: a form, a few views, some formula language or LotusScript, and a database was ready, replicated to laptops and usable offline. That ease created two challenges that every migration meets:

- **Scale and sprawl**: organisations accumulated hundreds or thousands of databases, many created by departments without central oversight.
- **Hidden logic**: business rules live in field formulas, agents, buttons and LotusScript libraries, often undocumented.

In addition, the Notes document model is flexible: each document can contain different fields, rich text with embedded objects, attachments and fine-grained access through readers and authors fields. Modern platforms model data differently, which makes migration a translation exercise, not a copy.

## Step 1: Inventory the Environment

The first deliverable is a complete inventory. For each database, collect:

| Attribute | Why it matters |
|---|---|
| Title, file path, server | Identification |
| Template and design | Databases based on the same template can be migrated together |
| Size and number of documents | Effort for data migration |
| Last modified and last used | Candidates for archiving or retirement |
| Number of users and owners | Stakeholders and impact |
| Forms, views and agents | Complexity of the application |
| Scheduled agents and integrations | Hidden processes that must keep running |
| Access control list and readers/authors fields | Security requirements |
| Business criticality | Prioritisation |

Usage data is crucial. In many environments a large share of databases has not been modified or opened for years. These do not need a modern application; they need a decision: delete, or archive in a read-only, searchable format that meets retention requirements.

## Step 2: Classify Databases

Classifying databases into a few types makes the scope manageable:

| Type | Typical examples | Typical target |
|---|---|---|
| Archive | Old projects, closed cases | Read-only archive or document management |
| Document library | Manuals, procedures, templates | SharePoint document libraries with metadata |
| Discussion and team room | Team collaboration, forums | Teams, SharePoint sites or retire |
| Simple form application | Requests, registrations, logs | SharePoint lists, Power Apps or simple web app |
| Workflow application | Approvals, quality procedures | Power Automate with SharePoint or a custom application |
| Complex business application | Contract management, planning, CRM-like systems | Custom web application or a standard product |

The classification immediately shows that a big part of the environment can move to standard platforms, while a smaller number of complex applications deserves a dedicated rebuild or a commercial product.

## Step 3: Choose Target Platforms

### Staying on HCL Domino

HCL continues to develop Domino, including web and mobile access, secure mail and Domino Leap, a low-code platform for building applications. For organisations with deep Domino skills and applications that work well, modernising within Domino can be sensible. The question is mainly strategic: does the organisation want to keep investing in Domino skills and infrastructure alongside its other platforms?

### Microsoft 365: SharePoint and Power Apps

Many organisations that already use Microsoft 365 for email and collaboration move document-centric and simple applications there. SharePoint and OneDrive are, in Microsoft's words, cloud-based services that help organisations share and manage content, knowledge and applications. Power Apps is described by Microsoft as a suite of apps, services and connectors plus a data platform for rapidly building custom business apps that connect to Microsoft Dataverse or other data sources such as SharePoint and SQL Server, running in the browser and on mobile devices. Combined with workflow automation, this covers many simple and medium-complexity Notes applications.

### Custom Web Applications

Complex applications with substantial business logic, integrations, performance requirements or external users are often better rebuilt as custom web applications. These give full control over data models, user experience, security and integration, and avoid squeezing complex logic into low-code tools beyond their comfort zone.

### Standard Products

Some Notes applications reimplemented generic functions, such as CRM, document management or helpdesk. For those, a standard SaaS product may be the best replacement, with migration of historical data.

## Step 4: Analyse Applications Before Rebuilding

For each application that will be rebuilt, analyse:

- **Forms and fields**: which data is captured, which fields are computed, which are mandatory.
- **Views**: how users find and group information; views often represent important reports.
- **Formulas and LotusScript**: validations, computed values, buttons and actions.
- **Agents**: scheduled or triggered background processes, such as reminders, escalations or data exchanges.
- **Workflows**: statuses, approvals, notifications and responsibilities.
- **Security**: database access, roles, readers and authors fields.

Interview the key users as well. Notes applications often evolved over years; users know which features matter and which are never used. A modern application does not need to replicate every view and button.

## Formula Language and LotusScript: Translating Logic

Notes applications contain two main kinds of code. Formula language appears in field defaults, input validation, input translation, computed fields, view selection formulas and buttons. LotusScript, a BASIC-like language, appears in agents, script libraries and event handlers. Translating them requires understanding what they do, not converting them line by line:

| Notes logic | What it usually does | Typical modern equivalent |
|---|---|---|
| Default value formulas | Prefill fields such as dates or the current user | Default values in forms or backend logic |
| Input validation formulas | Mandatory fields and format checks | Validation rules in the app and the backend |
| Computed fields | Derived values such as totals or statuses | Calculated columns, backend calculations or database views |
| View selection formulas | Which documents appear in a view | Queries, filters and saved views |
| Buttons and actions | Status changes, mail notifications | Commands in the app, workflow steps |
| Scheduled agents | Reminders, imports, clean-up | Scheduled workflows or background jobs |
| Script libraries | Shared business logic | Backend services or shared modules |

A useful technique is to export the design of each application and list all formulas and scripts, then mark each one as keep, simplify or drop together with key users. That list becomes the functional specification for the rebuild.

## Data Migration: Documents, Rich Text and Attachments

Data migration is usually the most underestimated part:

- **Document structure**: map Notes fields to columns, tables or entities. Documents created with different form versions may have inconsistent fields.
- **Rich text**: formatted text, tables, embedded images and doclinks must be converted, for example to HTML, or preserved as rendered documents.
- **Attachments**: extract and store them in the target, linked to the correct record.
- **Response hierarchies**: parent-response relations, common in discussion databases, need an explicit representation.
- **Metadata**: authors, creation and modification dates and history should be preserved where relevant for compliance.
- **Doclinks**: links between documents and databases must be rewritten to the new locations or redirected via a mapping.

Run trial migrations early, check samples with business users and automate the migration so it can be repeated until the final cut-over.

## Access Control and Security

Notes security combines access control lists at database level with readers and authors fields at document level, roles and sometimes encryption. Modern platforms use different concepts, such as site and list permissions, Dataverse security roles or authorisation in a custom backend. Copying the old model one-to-one is rarely possible and rarely desirable. Instead:

1. Document who needs which access, based on roles and processes.
2. Design the target authorisation model accordingly.
3. Migrate document-level restrictions carefully, especially for HR, legal or confidential data.
4. Test access with representative users, including negative tests that confirm people cannot see what they should not see.

## Workflows and Agents

Scheduled agents often perform tasks nobody remembers until they stop: reminders for expiring contracts, escalations, nightly imports, exports to finance. Identify every agent, its schedule and effect, and decide whether it is still needed. Rebuild needed ones as workflow automations or background jobs in the new application, with monitoring so failures are noticed.

## Integration With the Rest of the Landscape

Notes applications sometimes exchange data with ERP, HR or finance systems through agents, files or database connections. Map these integrations during the inventory, because they determine timing and dependencies. In the new architecture, replace file drops and direct database connections with APIs or managed integrations where possible.

## Migration in Waves

Migrating everything at once is risky and overloads users. A wave approach works better:

- **Wave 1**: retire unused databases and archive historical ones.
- **Wave 2**: move document libraries and simple applications to standard platforms.
- **Wave 3**: rebuild or replace workflow and complex business applications.
- **Final wave**: switch the remaining databases to read-only, then decommission the servers.

This is a variant of the strangler fig approach described by Martin Fowler: the new landscape gradually takes over until the old system can be switched off. Each wave delivers visible results and builds confidence.

## Archiving and Retention

Even after migration, organisations often need access to historical documents for legal, financial or quality reasons. Options include migrating history into the new applications, exporting to a document management system with metadata, or keeping a searchable read-only archive. Decide per database based on retention requirements and how often the history is consulted. Avoid keeping a full Domino environment running for years only to read old documents.

## Testing and Validation

For each migrated application, validate:

- Document counts and samples per form between source and target.
- Rich text and attachment fidelity on representative documents.
- Business rules, computed fields and workflows against the old behaviour.
- Access rights, including document-level restrictions.
- Links and references to migrated documents.
- User acceptance with key users before switching the old database to read-only.

## Change Management and Training

Long-time Notes users are used to particular ways of working: offline replicas, views and specific buttons. Explain why the change happens, involve power users as ambassadors, provide short targeted training and make sure support is available in the first weeks after each wave. Small improvements, such as better search or mobile access, help users experience the benefits.

## Governance After the Migration

One reason Notes environments sprawled is that building a database was easy and nobody tracked ownership. Modern low-code platforms can repeat that story. Before the first wave goes live, agree on governance: who may create sites, lists and apps, how ownership is recorded, how solutions are reviewed for security and data protection, and how unused solutions are cleaned up. Simple rules, such as a named owner per application and an annual review, prevent the next generation of unmanaged applications.

## Estimating Effort Realistically

Estimates for Notes migrations go wrong when they count databases instead of analysing them. A better approach is to estimate per category: archive and retire actions per database, a standard effort for document libraries, a small range for simple forms applications and an individual analysis for workflow and complex applications. Add explicit effort for data migration tooling, trial migrations, access testing, training and decommissioning. Re-estimate after the first wave, when real numbers replace assumptions, and adjust the plan accordingly.

## A Worked Example: Two Hundred Databases

Return to the engineering firm. The inventory shows that roughly two thirds of the databases have not been used in years. After approval by owners, they are archived in a read-only format. Document libraries and the quality manual move to SharePoint with metadata and an approval workflow. The equipment loan system and complaints database become Power Apps with SharePoint lists. The contract register, with reminders, integrations with finance and strict access rules, is rebuilt as a small custom web application. Each wave is tested with key users and the old databases are switched to read-only. Fourteen months later the Domino servers are decommissioned and the retiring administrator hands over a documented archive instead of a running platform.

## Common Mistakes

- Starting without a complete inventory and usage data.
- Migrating every database, including those nobody uses.
- Trying to rebuild complex applications in tools that do not fit their complexity.
- Underestimating rich text, attachments and document links.
- Copying the Notes security model instead of redesigning it.
- Forgetting scheduled agents and integrations.
- Switching off servers before archives and retention are arranged.
- Ignoring change management for long-time users.

## How Manifera Migrates Lotus Notes Applications

Manifera helps organisations leave Lotus Notes and Domino behind in a controlled way: inventories and classification, application analysis, data migration of documents, rich text and attachments, rebuilding complex applications as modern web applications and integrating them with Microsoft 365 and other systems. Our engineers in Ho Chi Minh City carry out these migrations, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: IT manager) Do we have to migrate all Notes databases?

No. Many are unused or historical. Retire or archive those, and migrate only what is still needed.

### (Scenario: Application owner) Can SharePoint replace our Notes workflow application?

Often, for simple workflows combined with Power Apps and automation. Complex logic is better served by a custom application.

### (Scenario: Compliance officer) How do we keep historical documents accessible?

Migrate them with metadata, export them to document management or keep a searchable read-only archive, based on retention requirements.

### (Scenario: Security officer) Can we keep the same access rights?

Not one-to-one. Redesign the authorisation model based on roles and test document-level restrictions carefully.

### (Scenario: CIO) How long does a Lotus Notes migration take?

It depends on the number and complexity of applications. Working in waves delivers results within months while the full programme may take longer.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: IT manager) Do we have to migrate all Notes databases?", "acceptedAnswer": {"@type": "Answer", "text": "No; retire or archive unused and historical databases."}},
    {"@type": "Question", "name": "(Scenario: Application owner) Can SharePoint replace our Notes workflow application?", "acceptedAnswer": {"@type": "Answer", "text": "Often for simple workflows; complex logic suits a custom application."}},
    {"@type": "Question", "name": "(Scenario: Compliance officer) How do we keep historical documents accessible?", "acceptedAnswer": {"@type": "Answer", "text": "Migrate with metadata, export to document management or keep a read-only archive."}},
    {"@type": "Question", "name": "(Scenario: Security officer) Can we keep the same access rights?", "acceptedAnswer": {"@type": "Answer", "text": "Not one-to-one; redesign by role and test carefully."}},
    {"@type": "Question", "name": "(Scenario: CIO) How long does a Lotus Notes migration take?", "acceptedAnswer": {"@type": "Answer", "text": "Depends on scope; waves deliver results within months."}}
  ]
}
</script>
