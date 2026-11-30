---
title: "Data Migration Strategy: Moving Data From Legacy Systems Without Losing Business Trust"
keywords: "data migration strategy, legacy data migration, data migration plan, data migration testing, erp data migration"
buyer_stage: "Decision"
target_persona: "Project Sponsor / IT Manager"
---

# Data Migration Strategy: Moving Data From Legacy Systems Without Losing Business Trust

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Data Migration Strategy: Moving Data From Legacy Systems Without Losing Business Trust",
  "description": "A practical data migration strategy for replacing legacy systems: why migrations fail, scoping what to migrate, data profiling, mapping and transformation rules, data cleansing ownership, migration approaches (big bang, phased, parallel run, trickle), tooling, rehearsals, reconciliation and validation, cut-over planning, rollback, archiving, privacy and governance.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-09",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/data-migration-strategy"},
  "about": [{"@type": "Thing", "name": "Data migration"}, {"@type": "Thing", "name": "Legacy system replacement"}],
  "citation": [
    {"@type": "CreativeWork", "name": "AWS: What is data migration", "url": "https://aws.amazon.com/what-is/data-migration/"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Strangler Fig pattern", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Anti-corruption Layer pattern", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer"},
    {"@type": "CreativeWork", "name": "GDPR Article 25: Data protection by design and by default", "url": "https://gdpr-info.eu/art-25-gdpr/"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Managing Incidents", "url": "https://sre.google/sre-book/managing-incidents/"}
  ]
}
</script>

The new system works. It passed user acceptance testing, the users like the screens and the integrations are green. Then the migrated data arrives. Customers appear twice, once with "BV" and once without. Open invoices from 2019 that were paid long ago show up as overdue. Product codes that the old system interpreted through a hidden lookup table now point to the wrong items. The sales team opens the new CRM on Monday, sees a customer list they do not recognise and quietly reopens the old system. Within weeks, trust in the new platform is gone.

Data migration is the part of system replacement projects that is most often underestimated and most often responsible for delays. It is not a technical copy job. It is the transfer of business memory from one system to another, including everything the old system and its users knew implicitly. This guide describes a strategy that treats migration as a project in its own right, with ownership, rehearsals and proof.

## Key Takeaways

- **Start migration work at the beginning of the project**, not after the new system is built.
- **Decide what not to migrate.** Archiving historical data is often better than converting it.
- **Profile the source data early** to understand quality, volumes and surprises.
- **Business owners must own data quality decisions**; IT cannot decide which duplicate customer is correct.
- **Rehearse the migration several times** with full production data and measured durations.
- **Reconcile and validate** with business-defined checks, not only record counts.
- **Plan cut-over and rollback** in detail, hour by hour.

## Why Data Migrations Fail

Common causes:

- **Late start**: migration is planned as a task at the end of the project, leaving no time for discovery and rehearsal.
- **Underestimated data quality issues**: duplicates, inconsistent codes, missing values and orphaned records.
- **Hidden business rules** in the old system, such as values whose meaning depends on other fields.
- **Unclear ownership**: nobody in the business is accountable for data decisions.
- **No reconciliation**: the migration "ran successfully" but nobody verified that balances, counts and key records are correct.
- **Insufficient rehearsals**: the first full run happens during the cut-over weekend.
- **Scope creep**: trying to migrate everything ever recorded.

Each of these can be prevented with planning and discipline.

## Step 1: Define Scope and Strategy Early

At project start, decide:

- **Which entities** must be migrated: customers, contacts, products, prices, open orders, open invoices, contracts, assets, historical transactions.
- **How much history**: all transactions since the beginning, a number of years, or only open items and balances.
- **What happens to the rest**: archived in a read-only store, kept in the old system in read-only mode or exported for legal retention.
- **The migration approach**: big bang, phased or parallel (see below).
- **Who owns each data domain** on the business side.

A common, effective strategy is to migrate master data and open items fully, migrate a limited period of history where users need it daily, and archive the rest in an accessible, searchable form. This reduces migration effort and avoids loading the new system with poor-quality historical data.

## Step 2: Profile the Source Data

Data profiling examines the actual content of the source systems:

- **Volumes** per table and entity.
- **Completeness**: share of empty fields in important columns.
- **Validity**: values outside expected formats or ranges, such as invalid postal codes or dates in the future.
- **Uniqueness**: duplicates in customers, products or other master data.
- **Consistency**: codes used differently across departments or years.
- **Referential integrity**: records pointing to non-existent parents.

Profiling should happen in the first weeks, using automated scripts on a copy of production data. The results shape the cleansing workload and often change the scope.

## Step 3: Map and Define Transformation Rules

For each target entity, define how source data is transformed:

| Mapping element | Example |
| --- | --- |
| Source fields | Customer name, legal form, chamber of commerce number |
| Target fields | Organisation name, legal form code, registration number |
| Transformation | Split legal form from name, map to code list |
| Defaults | Default payment terms when missing |
| Validation | Registration number must match national format |
| Handling of errors | Records failing validation go to an exception list |
| Owner | Finance data owner approves rules |

Document mapping rules in a structured specification that business owners review and approve. Many hidden rules surface here: a status code that means something different for records created before a certain year, a field used for two purposes by different departments, a magic value such as "9999" meaning "unknown".

## Step 4: Cleanse Data With Clear Ownership

Data cleansing decisions belong to the business. IT can identify duplicates and invalid values, but only the business can decide which customer record is correct, whether an inactive product may be deleted or how to treat old contracts.

Approaches:

- **Cleanse in the source system** where possible, so improvements also benefit current operations and the migration becomes simpler.
- **Cleanse during transformation** for systematic issues, such as formatting phone numbers or standardising codes.
- **Manual cleansing lists** for issues that require judgement, assigned to business users with deadlines.
- **Accept known issues** that are not worth fixing, documented and communicated.

Track cleansing progress with metrics, such as the number of duplicate customers remaining, and report them in project meetings.

## Step 5: Choose a Migration Approach

| Approach | Description | When it fits | Risks |
| --- | --- | --- | --- |
| Big bang | All data and users move in one cut-over | Tightly integrated processes, limited downtime acceptable | High risk concentration, complex rollback |
| Phased | Move by module, region, business unit or customer group | Separable processes or entities | Temporary integration between old and new |
| Parallel run | Both systems operate for a period, results compared | Critical calculations, regulatory processes | Double work for users, reconciliation effort |
| Trickle or incremental | Data synchronised continuously, cut-over is a switch | Systems that cannot have downtime | Complex synchronisation logic |

Phased and incremental approaches align with the strangler fig pattern described in Microsoft's architecture guidance, where a new system gradually takes over functions from the old one. They reduce risk but require temporary integration, often through an anti-corruption layer that translates between old and new data models.

## Step 6: Build Repeatable Migration Tooling

Migrations should be automated, repeatable and fast enough to run several times:

- **Extraction scripts** that read from source systems consistently.
- **Transformation logic** implementing the documented mapping rules, version-controlled and tested.
- **Loading** through the target system's APIs or import tools, respecting its validation rules, or directly into the database where the vendor supports it.
- **Logging** of every record processed, rejected or modified.
- **Exception reports** for records that fail validation.
- **Metrics** on duration and throughput.

Tools range from ETL platforms and cloud migration services to custom scripts. AWS's overview of data migration describes common patterns and services for moving data to the cloud. The choice depends on volumes, complexity and the target system's import capabilities. What matters most is repeatability: the same input should always produce the same output.

## Step 7: Rehearse, Rehearse, Rehearse

Plan at least three full rehearsals before go-live:

1. **First rehearsal**: run the full migration on a production copy, identify failures and measure duration.
2. **Second rehearsal**: after fixes, run again, with business users validating results.
3. **Dress rehearsal**: run exactly as planned for go-live, including timing, cut-over steps and communication.

Each rehearsal produces reconciliation results and lessons. Durations measured in rehearsals determine whether the cut-over fits in the available window. If a full migration takes 30 hours and the business accepts a weekend of downtime, there is little margin; optimise or choose an incremental approach.

## Step 8: Reconcile and Validate

Reconciliation proves that the migration is complete and correct:

- **Record counts** per entity in source, migrated and rejected.
- **Financial totals**: open receivables, open payables, stock values, contract values.
- **Key business figures**: number of active customers, open orders, active subscriptions.
- **Sample checks**: business users verify a random sample of records in detail.
- **Critical records**: top customers, largest contracts, special cases are checked individually.
- **Functional tests**: process migrated data through key workflows, such as invoicing an open order or renewing a migrated contract.

Define acceptance criteria with business owners before the first rehearsal. For example: open receivables must match to the cent, no critical customer may be missing, rejected records must be below a threshold and all explained.

## Step 9: Plan the Cut-Over

The cut-over plan describes every step from freezing the old system to opening the new one:

- **Freeze** of transactions in the old system, communicated in advance.
- **Final extraction** and migration run.
- **Reconciliation** and sign-off by business owners.
- **Integration switch**: connecting the new system to other applications.
- **User access** and communication.
- **Go or no-go decision points**, with criteria and decision makers.
- **Rollback plan**, describing how to return to the old system if critical problems appear.

Write the plan hour by hour, with owners and contact details. Hold a walk-through with everyone involved. Incident management practices, such as those in the Google SRE book, help coordinate the cut-over: one coordinator, clear roles and regular status updates.

## Step 10: Handle Post-Migration Issues

Even with excellent preparation, issues appear after go-live. Plan for:

- **A data issue channel** where users report incorrect data.
- **A small team** to analyse and fix data issues quickly.
- **Correction scripts** for systematic issues.
- **Ongoing reconciliation** during the first business cycles, such as month-end.
- **Read-only access** to the old system or archive for reference.

Users forgive occasional errors if they see quick, competent responses.

## Migrating Open Transactions

Master data is the foundation, but open transactions are where the business feels migration errors most directly. Open sales orders, purchase orders, invoices, contracts, service tickets and subscriptions are in the middle of their lifecycle when the switch happens. For each type, decide how it continues in the new system. An open sales order may be migrated with its delivered and undelivered quantities, so the new system can ship and invoice the remainder. An open invoice may be migrated as a balance per customer rather than as a full document, with the original PDF archived. A subscription must carry its next billing date, price and discounts exactly, or customers will be billed twice or not at all. Write test scenarios that take migrated open items through their next steps: delivering, invoicing, paying, renewing, cancelling. Many migration defects only appear when the migrated record is used, not when it is loaded.

## Integrations During Transition

Systems rarely live alone. During a phased migration, the old and new systems may need to exchange data for weeks or months, and surrounding systems such as the webshop, the warehouse system or the finance platform must be switched from the old to the new system at the right moment. Inventory every interface of the old system, decide when each one moves, and test the combinations that exist during transition. Temporary synchronisation between old and new should be designed as carefully as permanent integrations, with logging, error handling and a clear end date, because temporary solutions have a habit of becoming permanent.

## Estimating Migration Effort

Migration effort depends less on the number of records than on the number of entities, the quality of the source data, the number of source systems and the complexity of transformation rules. A useful planning approach is to estimate per entity: profiling, mapping, cleansing support, development, testing and reconciliation, multiplied by a complexity factor based on profiling results. For a typical system replacement, data migration can easily represent a significant share of total project effort, which surprises sponsors who planned it as a minor task. Making the estimate explicit early prevents migration from becoming the reason a go-live date slips.

## Communicating With Users

Users judge the new system by the data they see on day one. Tell them in advance what will be migrated and what will not, where they can find archived information, which known data issues remain and how to report problems. Involve key users in validating rehearsal results; they recognise wrong data instantly and become credible ambassadors when they can say they checked it themselves.

## Archiving Historical Data

Archiving is often the smartest way to handle history:

- **Read-only archive database** or data warehouse with the old data, searchable through a simple interface or reports.
- **Document exports**, such as PDFs of old invoices for legal retention.
- **Retention rules** aligned with legal requirements, for example tax retention periods, and GDPR principles of storage limitation.
- **Decommissioning** of the old system once the archive is validated, saving licences and maintenance.

## Privacy and Security During Migration

Migrations move large amounts of personal and sensitive data, often through intermediate environments. Apply data protection by design, as required by GDPR Article 25:

- **Minimise data**: do not migrate personal data that is no longer needed.
- **Secure migration environments** with access control and encryption.
- **Avoid production data in uncontrolled test environments**, or anonymise it where full data is not required.
- **Delete intermediate copies** after migration.
- **Log access** to migration data.

## Performance of the Migration Itself

Large migrations can take longer than the available cut-over window. Measure throughput during the first rehearsal and look for bottlenecks: loading through a target API that processes one record at a time, validation rules that trigger expensive lookups, indexes and triggers in the target database that slow bulk inserts, or network transfer between data centres. Common remedies include loading static master data days before cut-over and only migrating changes during the final window, using bulk import interfaces where the target supports them, disabling non-essential processing during load and re-enabling it afterwards, and parallelising independent entities. Every optimisation must be repeated in the next rehearsal, because a faster migration that produces different results is not an improvement.

## Testing Strategy for Migration Code

Migration code deserves the same engineering quality as application code, because its output becomes the foundation of the new system. Write unit tests for transformation rules using small, hand-crafted examples, including edge cases found during profiling. Keep a test data set that represents tricky real situations, anonymised where needed, and run it automatically on every change. Version the migration code alongside the mapping specification, so you can always explain which rule produced which result. After go-live, keep the code and logs for audit purposes until the old system is fully decommissioned.

## Governance and Roles

| Role | Responsibility |
| --- | --- |
| Migration lead | Plans and coordinates migration activities |
| Data owners (business) | Approve mapping rules, cleansing decisions and acceptance |
| Data analysts | Profile data, define rules, prepare reconciliation |
| Developers | Build extraction, transformation and loading |
| Testers | Validate results, functional tests on migrated data |
| Source and target system experts | Explain structures, constraints and import mechanisms |

Report migration status as a separate stream in project governance, with its own risks and milestones.

## Common Mistakes

- Starting migration work after the new system is built.
- Migrating all history by default.
- Letting IT make business data decisions.
- First full run during the cut-over weekend.
- Reconciling only record counts.
- No rollback plan.

## How Manifera Handles Data Migration

Manifera plans and executes data migrations as part of system replacements and legacy modernisation projects, from profiling and mapping to automated, repeatable migration tooling, rehearsals and reconciliation. We work closely with your business data owners, because trust in data is earned together. Our Amsterdam office at Herengracht 420 coordinates with stakeholders, and our engineers in Ho Chi Minh City build and run the migration pipelines, often overnight in European time. Since 2014 we have delivered more than 160 projects for over 120 clients. Read more about our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Project sponsor setting the plan) When should data migration start in a system replacement project?

At the beginning. Profiling, scoping and mapping should start in the first weeks, so data issues shape the project rather than surprise it at the end.

### (Scenario: CFO asking about history) Do we need to migrate all historical transactions?

Usually not. Migrate master data, open items and recent history users need daily, and archive older data in a searchable, read-only store that meets retention requirements.

### (Scenario: IT manager planning rehearsals) How many migration rehearsals do we need?

At least three full rehearsals on production copies: one to find issues, one for business validation and a dress rehearsal that follows the exact cut-over plan.

### (Scenario: Business owner signing off) How do we know the migration is correct?

Through reconciliation agreed in advance: record counts, financial totals, key business figures, sample checks and functional tests on migrated data.

### (Scenario: Marketing manager migrating CRM data) What should we watch out for when migrating customer and consent data?

Duplicates, outdated contacts and consent records. CEO Herre Roelevink advises using the migration to clean customer data and verify consent, because accurate data improves campaigns and keeps public information about your company consistent for search engines and AI assistants.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Project sponsor setting the plan) When should data migration start in a system replacement project?", "acceptedAnswer": {"@type": "Answer", "text": "At the beginning, with profiling, scoping and mapping in the first weeks."}},
    {"@type": "Question", "name": "(Scenario: CFO asking about history) Do we need to migrate all historical transactions?", "acceptedAnswer": {"@type": "Answer", "text": "Usually not; migrate master data, open items and recent history and archive the rest."}},
    {"@type": "Question", "name": "(Scenario: IT manager planning rehearsals) How many migration rehearsals do we need?", "acceptedAnswer": {"@type": "Answer", "text": "At least three full rehearsals on production copies."}},
    {"@type": "Question", "name": "(Scenario: Business owner signing off) How do we know the migration is correct?", "acceptedAnswer": {"@type": "Answer", "text": "Through agreed reconciliation of counts, totals, figures, samples and functional tests."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager migrating CRM data) What should we watch out for when migrating customer and consent data?", "acceptedAnswer": {"@type": "Answer", "text": "Duplicates, outdated contacts and consent records; use migration to clean data."}}
  ]
}
</script>
