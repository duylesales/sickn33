---
title: "Flyway vs Liquibase: Choosing a Database Migration Tool for Your Team"
keywords: "flyway vs liquibase, database migration tool, database schema migrations, database change management, schema versioning"
buyer_stage: "Consideration"
target_persona: "Lead Developer / Engineering Manager Standardising Database Change Management"
---

# Flyway vs Liquibase: Choosing a Database Migration Tool for Your Team

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Flyway vs Liquibase: Choosing a Database Migration Tool for Your Team",
  "description": "A practical comparison of Flyway vs Liquibase for database schema migrations: why versioned database change matters, how Flyway's versioned, repeatable and undo migrations and schema history table work, how Liquibase changelogs, changesets, preconditions, contexts and rollback work, SQL versus platform-agnostic formats, CI/CD integration, zero-downtime patterns, team workflow, governance and how to choose.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-06",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/flyway-vs-liquibase"},
  "about": [{"@type": "Thing", "name": "Flyway"}, {"@type": "Thing", "name": "Liquibase"}, {"@type": "Thing", "name": "Database migrations"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Flyway documentation", "url": "https://documentation.red-gate.com/fd"},
    {"@type": "CreativeWork", "name": "Flyway: Migrations", "url": "https://documentation.red-gate.com/fd/migrations-271585107.html"},
    {"@type": "CreativeWork", "name": "Redgate Flyway", "url": "https://www.red-gate.com/products/flyway/"},
    {"@type": "CreativeWork", "name": "Liquibase documentation", "url": "https://docs.liquibase.com/home.html"},
    {"@type": "CreativeWork", "name": "Liquibase: What is a Changelog?", "url": "https://docs.liquibase.com/concepts/changelogs/home.html"}
  ]
}
</script>

A Dutch logistics software company has four development teams working on one product with a PostgreSQL database. Schema changes are applied by hand: developers write SQL scripts, attach them to a ticket and an operations engineer runs them before a release. Twice this year a script was forgotten in production, once a script ran twice in acceptance, and nobody can say with certainty which changes have been applied in which environment. The engineering manager wants to standardise on a database migration tool and the shortlist is the usual one: Flyway or Liquibase.

Both tools solve the same core problem: they keep database changes in version control, apply them in order and record what has been applied where. They differ in philosophy, formats and features. This guide explains how each works, where they differ and how to choose for your team.

## Key Takeaways

- **Both tools track applied changes in the database itself**: Flyway uses a schema history table, Liquibase uses tracking tables, so every environment knows its own state.
- **Flyway is migration-file centric**: numbered SQL (or Java) migrations applied in order, with versioned, repeatable and undo migrations.
- **Liquibase is changelog centric**: a changelog lists changesets, written in SQL or in platform-agnostic XML, YAML or JSON.
- **Liquibase's platform-agnostic formats** can generate database-specific SQL and automatic rollback for some change types; Flyway's SQL-first approach gives exact control over what runs.
- **Both integrate with CI/CD and application start-up**, and both offer commercial editions with extra governance features.
- **The tool matters less than the discipline**: immutable migrations, review, automated application and backward-compatible changes.
- **Choose based on your team's preferences and database landscape**, not on feature lists alone.

## Why Versioned Database Changes Matter

Application code has long been versioned, reviewed and deployed automatically. Database changes often lag behind, applied manually and tracked in tickets or spreadsheets. That causes predictable problems: environments drift apart, deployments fail because the schema does not match the code, scripts run twice or not at all, and nobody can reproduce a database from scratch.

A migration tool fixes this by treating database changes like code:

- Every change is a file in version control, reviewed like any other change.
- The tool knows which changes have been applied in each environment.
- Deployments apply pending changes automatically and in order.
- Any environment can be rebuilt from an empty database.

## How Flyway Works

Flyway, developed by Redgate, centres on migrations. Its documentation describes three types: versioned, repeatable and baseline migrations, with versioned migrations coming in two forms, regular and undo.

- **Versioned migrations** have a version number and are applied exactly once, in order.
- **Repeatable migrations** are reapplied whenever their content changes, useful for views, procedures and functions.
- **Undo migrations** reverse the effect of the versioned migration with the same version and are executed with the undo command.
- **Baseline migrations** support starting from an existing database state.

The migrate command is described as the centrepiece of the Flyway workflow. It scans configured locations for migrations, compares them with what has been applied and applies the missing ones. The documentation gives the example of a database at version 5 with migrations available up to version 9: migrate applies 6, 7, 8 and 9 in order. Migrate is idempotent, so running it on an up-to-date database does nothing. To track what has been applied, when and by whom, Flyway adds a schema history table to the schema.

Migrations are most commonly written in SQL, including database-specific syntax such as PL/SQL and T-SQL, and Flyway also supports Java-based migrations for advanced data transformations. The command line and API offer commands including Migrate, Clean, Info, Validate, Undo, Baseline, Repair, Check and Snapshot. On the JVM, Flyway recommends using the Java API to migrate on application start-up. Callbacks let you hook into the migration lifecycle for housekeeping such as recompiling procedures or refreshing materialised views.

## How Liquibase Works

Liquibase centres on the changelog. Its documentation describes the changelog as a text-based file that sequentially lists all changes made to the database, which Liquibase uses to audit the database and execute changes that are not yet applied. An individual unit of change is a changeset. Main changelogs can include other changelogs, which helps teams avoid conflicts.

Changelogs can be written in SQL, XML, YAML or JSON. Liquibase describes two models:

- **The SQL model**: SQL statements directly in changesets, annotated with SQL comments.
- **The platform-agnostic model**: XML, YAML or JSON changelogs using Liquibase change types, from which Liquibase generates database-specific SQL. These formats can also generate automatic rollback statements for some changes.

Changesets can carry preconditions, contexts and labels to control precisely which changesets run in which environments. The update command deploys pending changes. Liquibase records applied changesets in tracking tables in the database and supports rollback.

## Side-by-Side Comparison

| Aspect | Flyway | Liquibase |
|---|---|---|
| Core concept | Ordered migration files | Changelog with changesets |
| Primary format | SQL, plus Java and scripts | SQL, XML, YAML, JSON |
| Database-agnostic changes | Not the focus; you write SQL per database | Platform-agnostic change types generate SQL |
| Tracking | Schema history table | Tracking tables |
| Rollback | Undo migrations | Rollback, automatic for some change types in non-SQL formats |
| Environment control | Configuration and locations | Contexts, labels and preconditions |
| Repeatable objects | Repeatable migrations | Changesets configured to rerun on change |
| Learning curve | Low for teams fluent in SQL | Slightly higher, more concepts |
| Ecosystem | CLI, API, build plugins, desktop tool | CLI, API, build plugins, governance features |

Both tools are actively developed and both offer commercial editions alongside their core products. Check the current editions and licence terms against your needs, because features such as advanced rollback, policy checks or drift reports may sit in paid tiers.

## When Flyway Fits Best

- Your team prefers writing plain SQL and wants to see exactly what runs.
- You use one database engine, or write engine-specific migrations anyway.
- You want a minimal set of concepts: numbered files applied in order.
- You run on the JVM and want migrations applied on application start-up via the API.

## When Liquibase Fits Best

- You support multiple database engines with one set of changes, for example a product installed at customers on different databases.
- You want automatic rollback generation for common change types.
- You need fine-grained control over which changes run where, using contexts, labels and preconditions.
- Governance features such as policy checks are important to your organisation.

## Writing Good Migrations

Whatever tool you choose, the same rules make migrations reliable:

- **Never edit an applied migration**: create a new one instead. Both tools validate checksums of applied changes and will complain about modifications.
- **One logical change per migration**: easier to review, test and troubleshoot.
- **Make migrations idempotent where practical**, especially for repeatable objects.
- **Separate schema changes from large data migrations**: big data updates may need batching and their own scheduling.
- **Review migrations like code**, including locking behaviour and performance on production-sized tables.
- **Test migrations against a production-like copy** before they reach production.

## Zero-Downtime Changes: Expand and Contract

Modern applications are deployed without downtime, often with old and new application versions running simultaneously. A migration that renames a column breaks the old version immediately. The expand and contract pattern avoids this:

1. **Expand**: add the new column or table alongside the old one; make the application write to both.
2. **Migrate data**: backfill the new structure, in batches if the table is large.
3. **Switch reads**: deploy the application version that reads from the new structure.
4. **Contract**: remove the old column or table in a later migration, after all application versions use the new structure.

Neither Flyway nor Liquibase does this for you; it is a discipline enforced through review.

## Rollback: Plan Forward Fixes

Rollback sounds attractive, but in practice many teams prefer forward fixes: if a migration causes problems, a new migration corrects it. Reasons include data loss risk in down migrations, the complexity of rolling back data changes and the fact that application code may already depend on the new schema. Keep rollback scripts for risky structural changes in early environments, but design production deployments around backward-compatible changes and forward fixes. Always have tested backups before significant changes.

## CI/CD Integration

A reliable pipeline treats the database like the application:

- **On every pull request**: apply all migrations to a fresh database in CI, run the test suite and validate that migrations have not been modified.
- **On deployment**: apply pending migrations automatically, either as a pipeline step or at application start-up.
- **Drift detection**: compare environments regularly to detect manual changes.
- **Approvals**: require extra review for destructive changes such as dropping tables.

Running migrations as a separate pipeline step gives more control and clearer logs than application start-up in environments with multiple instances, where several instances might try to migrate concurrently. Both tools use locking to avoid concurrent application, but a dedicated step is easier to monitor.

## Introducing a Tool on an Existing Database

Most teams adopt a migration tool on a database that already exists. The usual approach is to create a baseline: capture the current schema as a starting point, mark it as applied in existing environments and start versioning new changes from there. Flyway supports this with its baseline command and baseline migrations. Before baselining, compare environments and resolve differences, otherwise the baseline hides drift that will cause surprises later.

## Team Workflow and Conflicts

With several teams adding migrations in parallel, version conflicts happen: two branches both add migration 42. Common solutions:

- Use timestamps instead of sequential numbers for versions.
- Allow out-of-order application in development environments if the tool supports it, while keeping production strict.
- In Liquibase, split changelogs per module or team and include them in a main changelog.
- Rebase and renumber before merging, enforced by a CI check.

## Data Migrations and Reference Data

Schema migrations often come with data: reference tables, configuration values or transformations of existing records. Keep reference data in versioned migrations so every environment has the same values. For large data transformations, consider separate, monitored jobs instead of blocking a deployment with a migration that runs for an hour. Make data migrations restartable and test them on production-sized data.

## Governance and Compliance

In regulated environments, database changes must be auditable: who changed what, when and why, with approval. A migration tool provides the technical record; combine it with pull request reviews, protected branches and deployment approvals for a complete audit trail. Restrict manual production database access so the migration tool remains the only path for schema changes.

## Views, Procedures and Other Database Objects

Tables are only part of a database. Views, stored procedures, functions and triggers change frequently and are awkward to manage as a long sequence of versioned scripts, because each change requires copying the complete definition into a new file. Flyway's repeatable migrations address this: the file holds the current definition and is reapplied whenever its content changes. In Liquibase, the same effect is achieved with changesets that are configured to run again when their content changes. Either way, keeping one file per object makes code review far easier, because reviewers see a normal diff of the object definition instead of a full new copy.

## Testing Migrations Properly

A migration that works on an empty development database can still fail in production. Good test practice includes:

- Applying the full migration history to an empty database in CI to prove that environments can be rebuilt.
- Applying only the new migrations to a copy of a production-like database, including realistic data volumes.
- Measuring the duration and locking behaviour of migrations on large tables.
- Running the application test suite against the migrated schema.
- Testing the previous application version against the new schema when you deploy without downtime.

Ephemeral databases in containers make these checks cheap enough to run on every pull request.

## An Evaluation Checklist

Before committing to one tool, run a short proof of concept with a real slice of your schema and pipeline. Evaluate:

| Question | Why it matters |
|---|---|
| Which databases must we support, now and in the next years? | Multi-database support favours Liquibase's platform-agnostic model |
| Does the team prefer writing SQL or declarative change types? | Developer adoption determines success |
| How do we handle rollback in practice? | Influences the value of automatic rollback |
| Which governance features do we need, and in which edition? | Avoid surprises in licensing |
| How do we integrate with our build tool and pipeline? | Both integrate, but details differ |
| How will we handle parallel work across teams? | Versioning and changelog structure |

The proof of concept usually settles the question faster than any comparison article, including this one.

## A Worked Example: Four Teams, One Database

Return to the logistics software company. After a short evaluation, the teams choose Flyway because they all write PostgreSQL-specific SQL and value its simplicity. They baseline the production schema after reconciling differences between environments, adopt timestamp-based versions to avoid conflicts and add a CI job that applies all migrations to a fresh database for every pull request. Deployments apply migrations in a dedicated pipeline step. Column renames and table splits follow the expand and contract pattern. Within two months, forgotten scripts are history, every environment can be rebuilt from scratch and the operations engineer no longer runs SQL by hand. Had the company sold an on-premise product supporting several database engines, Liquibase's platform-agnostic changelogs would have been the stronger choice.

## Common Mistakes

- Editing migrations that have already been applied.
- Allowing manual changes in production alongside the tool.
- Renaming or dropping columns in one step during zero-downtime deployments.
- Running long data migrations inside a deployment without batching.
- Relying on rollback instead of designing backward-compatible changes.
- Baselining without first reconciling environment drift.
- Choosing a tool based on a feature list rather than team habits and database landscape.

## How Manifera Implements Database Change Management

Manifera helps teams introduce and improve database change management: tool selection, baselining existing databases, migration conventions, CI/CD pipelines, zero-downtime patterns and governance for regulated environments. Our engineers in Ho Chi Minh City implement these practices in the products we build and maintain, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Engineering manager) Is Flyway or Liquibase better?

Neither universally. Flyway suits SQL-first teams on one database; Liquibase suits multi-database products and teams that want platform-agnostic changes and fine-grained control.

### (Scenario: Developer) Can I edit a migration after it has run?

No. Create a new migration. Both tools validate applied changes and modifications cause errors and inconsistencies.

### (Scenario: DBA) How do we start with an existing production database?

Reconcile environments, create a baseline of the current schema and version all changes from there.

### (Scenario: DevOps engineer) Should migrations run at application start-up?

It works, but a dedicated pipeline step gives more control and clearer logs, especially with multiple instances.

### (Scenario: Product owner) Do we need rollback scripts for every change?

Not necessarily. Design backward-compatible changes, use forward fixes and keep tested backups for risky changes.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Engineering manager) Is Flyway or Liquibase better?", "acceptedAnswer": {"@type": "Answer", "text": "Flyway suits SQL-first teams; Liquibase suits multi-database products and fine-grained control."}},
    {"@type": "Question", "name": "(Scenario: Developer) Can I edit a migration after it has run?", "acceptedAnswer": {"@type": "Answer", "text": "No; create a new migration."}},
    {"@type": "Question", "name": "(Scenario: DBA) How do we start with an existing production database?", "acceptedAnswer": {"@type": "Answer", "text": "Reconcile environments, baseline and version from there."}},
    {"@type": "Question", "name": "(Scenario: DevOps engineer) Should migrations run at application start-up?", "acceptedAnswer": {"@type": "Answer", "text": "Possible, but a pipeline step gives more control."}},
    {"@type": "Question", "name": "(Scenario: Product owner) Do we need rollback scripts for every change?", "acceptedAnswer": {"@type": "Answer", "text": "Not necessarily; prefer backward-compatible changes and forward fixes."}}
  ]
}
</script>
