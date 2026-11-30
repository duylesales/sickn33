---
title: "SQL Server to PostgreSQL Migration: Licensing, Compatibility and Risk"
keywords: "sql server to postgresql migration, migrate mssql to postgres, sql server licensing costs, babelfish postgresql, database migration services"
buyer_stage: "Consideration"
target_persona: "CTO / IT Manager"
---

# SQL Server to PostgreSQL Migration: Licensing, Compatibility and Risk

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SQL Server to PostgreSQL Migration: Licensing, Compatibility and Risk",
  "description": "A guide for companies considering a SQL Server to PostgreSQL migration: business drivers such as licensing and version support, when staying on SQL Server is the better choice, assessing the database and dependent applications, key compatibility differences in data types, T-SQL and procedures, case sensitivity and collations, ORMs and application changes, reporting and ETL tools, migration tooling including AWS DMS and Babelfish, data migration and cutover strategies, performance testing, operations on PostgreSQL, risks and a phased plan.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-29",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/sql-server-to-postgresql-migration"},
  "citation": [
    {"@type": "CreativeWork", "name": "Microsoft Lifecycle: SQL Server 2016", "url": "https://learn.microsoft.com/en-us/lifecycle/products/sql-server-2016"},
    {"@type": "CreativeWork", "name": "Babelfish for PostgreSQL", "url": "https://babelfishpg.org/"},
    {"@type": "CreativeWork", "name": "AWS Database Migration Service User Guide", "url": "https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html"},
    {"@type": "CreativeWork", "name": "Npgsql Entity Framework Core provider", "url": "https://www.npgsql.org/efcore/"}
  ]
}
</script>

Microsoft SQL Server has been the database behind countless business applications for decades: ERP extensions, order systems, portals, reporting databases and line-of-business tools built in .NET. It is reliable and well supported. But licensing costs, version end-of-support dates and the move to cloud-native architectures lead many companies to ask whether PostgreSQL, the leading open-source relational database, would serve them better.

A SQL Server to PostgreSQL migration can reduce costs and increase flexibility, but it is not a simple export and import. Differences in SQL dialect, data types, procedural code, tooling and application behaviour create real risks. This guide explains the drivers, the compatibility issues and a structured approach that keeps risk under control.

## Key Takeaways

- **Licensing and flexibility** are the main drivers; version end-of-support dates often trigger the decision.
- **Not every system should migrate**: heavy dependence on SQL Server features or tooling may make staying the better choice.
- **Assess the database and all dependent applications, reports and integrations** before deciding.
- **Key differences** include data types, T-SQL versus PL/pgSQL, case sensitivity, collations, identity handling and transaction behaviour.
- **Applications using ORMs** such as Entity Framework Core migrate more easily than those with extensive stored procedures.
- **Tools help but do not replace engineering**: schema conversion tools, AWS DMS and Babelfish each solve part of the problem.
- **Plan data migration, testing and cutover carefully**, with performance tests on realistic data.

## Business Drivers

Common reasons to migrate:

- **Licensing costs**: SQL Server Standard and Enterprise editions are licensed per core or through server and client access licences, and costs grow with hardware and virtualisation. PostgreSQL has no licence fees.
- **Cloud flexibility**: PostgreSQL is available as a managed service on all major clouds and many European providers, which supports sovereignty and multi-cloud strategies.
- **Version support**: Microsoft's lifecycle policy ends extended support for each SQL Server version after a defined period; SQL Server 2016 reached the end of extended support on 14 July 2026, with paid Extended Security Updates available only for critical security fixes, and later versions follow on their published lifecycle dates. An upgrade is needed anyway, which makes it a natural moment to evaluate alternatives.
- **Ecosystem and extensions**: PostgreSQL offers extensions such as PostGIS for geospatial data, pgvector for vector search and many others.
- **Talent and tooling**: PostgreSQL skills are widespread, especially in teams working with open-source stacks.

## When Staying on SQL Server Is Better

Migration is not always the right choice:

- **Heavy use of SQL Server-specific features**, such as extensive T-SQL procedures, SQL Server Integration Services, Reporting Services, Analysis Services or Service Broker, increases effort significantly.
- **Third-party applications** that only support SQL Server cannot move.
- **Existing licence agreements**, such as enterprise agreements or Azure Hybrid Benefit, may reduce the cost advantage.
- **Short remaining application lifetime**, where replacing the application soon makes migration wasteful.
- **Limited team capacity** to learn and operate a new database.

A careful assessment compares migration costs and risks with the savings and benefits over several years.

## Assessment

Assess the full landscape:

- **Databases**: number, size, schemas, tables, views, stored procedures, functions, triggers and jobs.
- **Applications**: languages, frameworks, data access methods, such as ORM, ADO.NET or dynamic SQL.
- **Reports and BI**: SSRS reports, Power BI datasets, Excel connections and other consumers.
- **ETL and integrations**: SSIS packages, linked servers, replication and external tools.
- **Operational features**: SQL Server Agent jobs, backups, high availability and monitoring.
- **Security**: logins, roles, row-level security and encryption.

Schema conversion tools, such as AWS Schema Conversion Tool, can generate assessment reports that estimate how much code converts automatically. Combine them with manual review of the most complex parts.

## Compatibility Differences

| Area | SQL Server | PostgreSQL | Migration consideration |
| --- | --- | --- | --- |
| Procedural language | T-SQL | PL/pgSQL and other languages | Procedures and functions need rewriting |
| Identifier case | Typically case-insensitive with default collations | Unquoted identifiers folded to lower case | Naming conventions and quoting must be consistent |
| String comparison | Case-insensitive by default collations | Case-sensitive by default | Use citext, ILIKE, or nondeterministic ICU collations where needed |
| Unicode strings | NVARCHAR, NCHAR | text and varchar with UTF-8 encoding | Generally straightforward |
| Date and time | datetime, datetime2, datetimeoffset | timestamp, timestamptz | Choose carefully, especially for time zones |
| Identity columns | IDENTITY | Identity columns or sequences | Reset sequence values after data load |
| Booleans | bit | boolean | Mapping and application code adjustments |
| Pagination | TOP, OFFSET FETCH | LIMIT, OFFSET FETCH | Query changes |
| Temporary tables | Local and global temp tables | Temporary tables per session | Different semantics for global temp tables |
| Transactions and DDL | DDL can be transactional in many cases | DDL is transactional | Mostly an advantage, but test scripts |
| Scheduling | SQL Server Agent | pg_cron or external schedulers | Jobs must be recreated |

Case sensitivity deserves special attention. An application that relies on case-insensitive comparisons, for example when matching email addresses or product codes, can behave differently on PostgreSQL without changes. Decide on a strategy, such as normalising data, using citext columns or case-insensitive collations, and test it.

## Stored Procedures and Business Logic

Applications with business logic in T-SQL stored procedures are the most expensive to migrate. Options:

- **Rewrite procedures in PL/pgSQL**, keeping logic in the database.
- **Move logic into the application layer**, which can improve testability and portability but changes architecture.
- **Use Babelfish for Aurora PostgreSQL**, which understands T-SQL and the SQL Server wire protocol for many features, reducing changes for some applications.

Babelfish is available as an open-source project and as a feature of Amazon Aurora PostgreSQL. It does not support every SQL Server feature, so evaluate compatibility with its assessment tooling. It can be a stepping stone, allowing applications to move first and code to be modernised over time.

## Application Changes

Applications using Entity Framework Core can switch to the Npgsql provider, often with modest changes: connection strings, provider configuration, data type mappings and fixing queries that depend on SQL Server-specific behaviour. Applications with raw SQL, dynamic queries or ADO.NET code require more work, since each query must be reviewed. Check:

- Functions such as GETDATE, ISNULL, LEN and string concatenation with plus signs.
- Square bracket identifiers.
- Implicit type conversions that PostgreSQL rejects.
- Error codes and exception handling.
- Transaction isolation behaviour and locking assumptions.

Automated tests are invaluable: a good test suite run against PostgreSQL reveals most incompatibilities quickly.

## Reporting, BI and ETL

Reporting and ETL are often forgotten until late. SSRS reports may keep working against PostgreSQL through ODBC or other drivers, but performance and query syntax need testing. Power BI connects to PostgreSQL natively. SSIS packages must be rebuilt or replaced, for example with orchestration tools, cloud ETL services or code-based pipelines. Linked servers and cross-database queries need redesign. Include all consumers, including spreadsheets maintained by business users, in the inventory and test plan.

## Migration Tooling

Several tools support parts of the migration:

- **Schema conversion tools**, such as AWS Schema Conversion Tool, to convert schemas and some procedural code.
- **AWS Database Migration Service** for full load and ongoing replication through change data capture, enabling near-zero-downtime cutovers.
- **pgloader** for loading data from SQL Server into PostgreSQL.
- **Azure Database Migration Service** and partner tools for Azure targets.
- **Babelfish** for T-SQL compatibility.

Tools accelerate work, but converted code must be reviewed and tested by engineers who understand both databases.

## Data Migration and Cutover

Choose a cutover strategy based on downtime tolerance:

- **Offline migration**: stop the application, migrate data, validate and restart on PostgreSQL. Simple, but downtime depends on data volume.
- **Online migration with replication**: perform an initial load, replicate ongoing changes with change data capture, then switch over in a short window.
- **Phased migration**: move modules or databases one at a time, with integration between old and new during transition.

Validate data with row counts, checksums and business-level reconciliations, such as order totals per month. Rehearse the cutover in a staging environment, measure its duration and prepare a rollback plan.

## Performance Testing

Query planners differ. A query that performs well on SQL Server may need different indexes or rewriting on PostgreSQL, and vice versa. Test with production-like data volumes and realistic workloads:

- Analyse slow queries with EXPLAIN ANALYZE.
- Review indexes, including PostgreSQL-specific options such as partial and expression indexes.
- Tune configuration for memory, connections and autovacuum.
- Use connection pooling, such as PgBouncer, for applications with many connections.

Plan time for tuning before go-live, not after. Capture a baseline of response times for the most important screens and reports on SQL Server, so you can show objectively that the PostgreSQL version performs at least as well, and focus tuning where it does not.

## Operating PostgreSQL

Operational practices differ:

- **Managed services** handle backups, patching and high availability, and are the default for most companies.
- **Vacuum and autovacuum** manage storage and statistics; monitor them, especially for heavily updated tables.
- **Backups and point-in-time recovery** must be configured and tested.
- **Monitoring** of queries, locks, replication and resource usage.
- **Upgrades** of major versions, planned yearly or every few years.

Train the team in PostgreSQL operations, or use a partner with that experience, before the production cutover.

## Estimating Effort

Migration effort is driven less by data volume than by code and dependencies. A database with a few hundred tables accessed through an ORM, few stored procedures and standard reports can often migrate in weeks. A database with thousands of lines of T-SQL, dozens of SSIS packages, linked servers and many consuming applications may take many months. Build the estimate from the inventory: count and classify procedures by complexity, list every consuming application and report, identify features without direct equivalents and include time for testing, performance tuning, cutover rehearsals and hypercare. Testing and validation typically take a substantial share of total effort, so do not let a fast schema conversion create false confidence. Present the estimate with ranges and assumptions, and refine it after the proof of concept, which usually reveals the real complexity.

## Security and Access Model

SQL Server logins, Windows authentication, database roles and permissions must be mapped to PostgreSQL roles and privileges. Many organisations use the migration to clean up: remove unused accounts, replace shared logins with application-specific roles, integrate authentication with Microsoft Entra ID or another identity provider where the managed service supports it and apply least privilege. Row-level security exists in both databases but with different syntax and behaviour, so policies need rewriting and testing. Review encryption at rest and in transit, auditing requirements and how database administrators access production, especially for systems in scope of NIS2 or DORA.

## Hybrid Periods

During phased migrations, some applications may still use SQL Server while others already use PostgreSQL. Plan synchronisation between them, using replication tools or integration services, and define which database is the source of truth for each dataset at each stage. Keep hybrid periods short, because synchronisation adds cost and risk.

## Risks and Mitigations

| Risk | Mitigation |
| --- | --- |
| Hidden dependencies on SQL Server | Thorough inventory of applications, reports, jobs and integrations |
| Behavioural differences, such as case sensitivity | Explicit strategy and automated tests |
| Performance regressions | Load tests with realistic data and tuning before go-live |
| Data loss or inconsistency | Reconciliation, rehearsals and rollback plans |
| Underestimated stored procedure effort | Early assessment and phased modernisation, possibly with Babelfish |
| Team unfamiliarity | Training, managed services and experienced partners |

## A Phased Plan

1. **Assessment and business case**: inventory, compatibility analysis, cost comparison over several years.
2. **Proof of concept**: migrate one representative database and application, run tests and measure performance.
3. **Design**: target architecture, managed service choice, cutover strategy and testing approach.
4. **Conversion**: schema, code, application changes, reports and ETL.
5. **Testing**: functional, performance, data validation and user acceptance.
6. **Cutover rehearsals** and final migration.
7. **Hypercare and optimisation**: monitoring, tuning and decommissioning SQL Server licences.

## How Manifera Supports SQL Server to PostgreSQL Migration

Manifera migrates business applications and databases, including .NET applications from SQL Server to PostgreSQL on managed cloud services in EU regions. Since 2014 we have delivered more than 160 projects for over 120 clients, including legacy modernisation and cloud migrations. We assess dependencies, convert schemas and code, adapt applications and Entity Framework models, rebuild ETL and reports where needed and plan tested cutovers. Our office at Herengracht 420 in Amsterdam coordinates the work, carried out by our development centre in Ho Chi Minh City. See our [migration to NL and EU cloud services](https://www.manifera.com/services/migration-to-nl-euro-cloud-en/).

## Frequently Asked Questions (FAQ)

### (Scenario: CFO reviewing licence costs) How much can we save by moving from SQL Server to PostgreSQL?

It depends on your licence model, core counts and agreements. Compare current and future licence costs with migration and operating costs over several years in a business case.

### (Scenario: CTO with many stored procedures) Is migration realistic if we have a lot of T-SQL code?

It is possible but costly. Options include rewriting in PL/pgSQL, moving logic to the application or using Babelfish as a stepping stone. Assess the code volume and complexity first.

### (Scenario: Developer using Entity Framework) How hard is it to migrate an EF Core application?

Often manageable: switch to the Npgsql provider, adjust mappings and fix SQL Server-specific queries, with automated tests to find issues.

### (Scenario: IT manager planning downtime) Can we migrate without long downtime?

Yes, with an initial load plus change data capture replication, for example using AWS DMS, followed by a short switchover window.

### (Scenario: Marketing manager focused on AI visibility) Does a database migration affect our website or visibility?

Not if planned well. Test performance and availability of public pages carefully. CEO Herre Roelevink advises scheduling cutovers to protect public sites, because errors during migration can affect how search engines and AI crawlers see your site.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CFO reviewing licence costs) How much can we save by moving from SQL Server to PostgreSQL?", "acceptedAnswer": {"@type": "Answer", "text": "It depends; build a multi-year business case."}},
    {"@type": "Question", "name": "(Scenario: CTO with many stored procedures) Is migration realistic if we have a lot of T-SQL code?", "acceptedAnswer": {"@type": "Answer", "text": "Possible but costly; consider rewrites, application logic or Babelfish."}},
    {"@type": "Question", "name": "(Scenario: Developer using Entity Framework) How hard is it to migrate an EF Core application?", "acceptedAnswer": {"@type": "Answer", "text": "Often manageable with the Npgsql provider and tests."}},
    {"@type": "Question", "name": "(Scenario: IT manager planning downtime) Can we migrate without long downtime?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with replication and a short switchover."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager focused on AI visibility) Does a database migration affect our website or visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Not if planned and tested well."}}
  ]
}
</script>
