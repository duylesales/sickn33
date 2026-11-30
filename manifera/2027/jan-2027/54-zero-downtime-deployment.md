---
title: "Zero Downtime Deployment: Database Migrations and Releases Without Maintenance Windows"
keywords: "zero downtime deployment, zero downtime database migration, expand and contract migration, rolling deployment, canary release"
buyer_stage: "Consideration"
target_persona: "CTO / DevOps Lead"
---

# Zero Downtime Deployment: Database Migrations and Releases Without Maintenance Windows

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Zero Downtime Deployment: Database Migrations and Releases Without Maintenance Windows",
  "description": "A technical guide to zero downtime deployment for business applications: why maintenance windows become a problem, deployment strategies such as rolling, blue-green and canary, application requirements like statelessness and graceful shutdown, backward compatible database migrations with the expand and contract pattern, handling locks on large tables, data backfills, feature flags, API and message compatibility, caches and sessions, rollback strategy, monitoring during releases and a step-by-step adoption path.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-27",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/zero-downtime-deployment"},
  "citation": [
    {"@type": "CreativeWork", "name": "Martin Fowler: Parallel Change", "url": "https://martinfowler.com/bliki/ParallelChange.html"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Blue Green Deployment", "url": "https://martinfowler.com/bliki/BlueGreenDeployment.html"},
    {"@type": "CreativeWork", "name": "Pete Hodgson on martinfowler.com: Feature Toggles", "url": "https://martinfowler.com/articles/feature-toggles.html"},
    {"@type": "CreativeWork", "name": "PostgreSQL documentation: Explicit Locking", "url": "https://www.postgresql.org/docs/current/explicit-locking.html"}
  ]
}
</script>

For years, many business applications were released on Saturday nights. A banner announced maintenance, users were logged out, the team deployed a new version, ran database scripts and hoped everything worked before Monday. That model breaks down as businesses operate around the clock: customers order at night, partners integrate through APIs at all hours, international teams work in different time zones and every maintenance window costs revenue and goodwill. It also discourages frequent releases, which makes each release bigger and riskier.

Zero downtime deployment means releasing new versions without interrupting users. The application side is well understood; the hard part is usually the database. This guide explains deployment strategies, application requirements and, in detail, how to change database schemas without maintenance windows.

## Key Takeaways

- **Zero downtime requires that old and new versions can run side by side**, briefly or for longer, against the same database.
- **Choose a deployment strategy**: rolling, blue-green or canary, depending on infrastructure and risk.
- **Applications must be stateless, handle graceful shutdown and expose health checks.**
- **Use the expand and contract pattern** for database changes: add new structures, migrate, switch, then remove old ones in later releases.
- **Watch for locks** when altering large tables, and backfill data in batches.
- **Use feature flags** to separate deployment from release of functionality.
- **Monitor closely during releases** and keep rollback simple.

## Why Maintenance Windows Become a Problem

- **Business impact**: downtime blocks orders, bookings and integrations.
- **Release frequency**: when releases require downtime, teams release less often, so each release contains more change and more risk.
- **Team burden**: night and weekend work leads to fatigue and mistakes.
- **Customer expectations and contracts**: availability commitments leave little room for planned downtime.

Zero downtime deployment supports smaller, more frequent releases, which DORA research associates with better stability as well as speed.

## Deployment Strategies

| Strategy | How it works | Strengths | Considerations |
| --- | --- | --- | --- |
| Rolling | Instances are replaced gradually with the new version | Simple, built into Kubernetes and many platforms | Old and new versions run together during rollout |
| Blue-green | A complete new environment is deployed, then traffic switches | Fast switch and fast rollback | Double capacity during switch; database shared between environments |
| Canary | A small share of traffic goes to the new version first, then increases | Limits impact of problems, data-driven decisions | Requires traffic routing and good monitoring |

Martin Fowler's description of blue-green deployment notes that the database is often the tricky part, because both environments typically share it. The same applies to rolling and canary deployments: at some point, two application versions use the same schema.

## Application Requirements

For any strategy, applications need:

- **Statelessness**: no user sessions or files stored only on one instance. Use shared session stores, cookies or tokens, and object storage for files.
- **Health checks**: readiness checks that indicate when an instance can receive traffic, and liveness checks for restarts.
- **Graceful shutdown**: on termination, stop accepting new requests, finish in-flight requests and close connections cleanly.
- **Backward compatible configuration**: new settings with defaults, so old and new versions can share configuration during rollout.
- **Fast startup**, so new instances become ready quickly.

Background workers need similar care: they should finish or safely abandon jobs during shutdown, and jobs must be idempotent so they can be retried.

## The Core Problem: Schema Changes

Consider renaming a column from "customer_name" to "full_name". If you rename it and deploy the new code, old instances still running during rollout will fail when they query "customer_name". If you deploy code first, it fails because "full_name" does not exist yet. A naive migration forces downtime: stop everything, migrate, start the new version.

The solution is to break changes into steps where every intermediate state is compatible with both the old and the new application version.

## The Expand and Contract Pattern

The expand and contract pattern, also called parallel change, splits a breaking change into compatible steps:

1. **Expand**: add the new structure without removing the old one. For the rename, add a new column "full_name".
2. **Dual write**: deploy application code that writes to both columns and reads from the old one, or reads from the new one with fallback.
3. **Backfill**: copy existing data from "customer_name" to "full_name" in batches.
4. **Switch reads**: deploy code that reads from the new column, still writing both if needed for rollback.
5. **Stop writing the old structure**: deploy code that uses only "full_name".
6. **Contract**: in a later release, remove the old column.

Each step is a separate deployment. It takes more releases, but each is safe, reversible and can happen during business hours. Track multi-step migrations in the backlog as a single item with sub-tasks, so the final contract step is not forgotten and old columns do not linger for years. The same pattern applies to splitting tables, changing data types, moving data to new tables or changing relationships.

## Common Migration Rules

Simple rules prevent most problems:

- **Adding a nullable column or a column with a default** is usually safe.
- **Adding a table** is safe.
- **Removing a column** is safe only after no running code uses it.
- **Renaming columns or tables** directly is not safe; use expand and contract.
- **Adding NOT NULL constraints** should happen after backfilling, and on large tables with techniques that avoid long locks.
- **Changing column types** usually requires a new column and migration.
- **Adding indexes** on large tables should use concurrent or online index creation where the database supports it.

Encode these rules in a migration checklist and review migrations at least as carefully as application code.

## Locks on Large Tables

Schema changes can take locks that block reads or writes. On a small table, the lock lasts milliseconds; on a table with hundreds of millions of rows, an operation that rewrites the table can block the application for minutes. Behaviour depends on the database:

- **PostgreSQL** documents which commands take which lock levels. Some operations, such as adding a column with a constant default in recent versions, are fast metadata changes, while others rewrite the table. Creating indexes concurrently avoids blocking writes.
- **MySQL** supports online DDL for many operations, and tools exist for online schema changes on large tables.
- **SQL Server** offers online index operations in certain editions.

Test migrations against production-like data volumes, set lock timeouts so migrations fail fast rather than block the application and schedule heavy operations at lower-traffic times even when no downtime is expected.

## Data Backfills

Backfilling millions of rows in one statement can lock tables, fill transaction logs and overload replicas. Instead:

- Process data in batches of manageable size.
- Commit each batch separately.
- Throttle to limit load on the database and replicas.
- Make the backfill idempotent and resumable.
- Monitor progress and database health.

Run backfills as background jobs rather than as part of the deployment pipeline, so deployments stay fast and predictable.

## Feature Flags

Feature flags separate deploying code from releasing functionality. New features can be deployed disabled, then enabled for internal users, a percentage of customers or specific tenants. Benefits:

- **Lower release risk**: problems can be fixed by turning off a flag rather than redeploying.
- **Smaller pull requests**: unfinished features can be merged safely.
- **Controlled rollouts** and experiments.

Pete Hodgson's article on feature toggles describes different kinds of flags and their lifecycles. Manage flags deliberately: document owners and remove flags once features are fully released, to avoid accumulating complexity.

## API and Message Compatibility

Zero downtime is not only about databases. During rollout, clients may call old or new versions, and services may exchange messages across versions:

- **APIs**: add fields and endpoints compatibly; never remove or change meaning without versioning.
- **Messages and events**: consumers must handle both old and new formats during transitions; use schema registries and compatibility rules.
- **Frontends**: single-page applications loaded before a deployment may call new backends; keep APIs backward compatible for at least one release.
- **Mobile apps**: old app versions may remain in use for months, requiring longer compatibility periods.

## Caches and Sessions

Cached data may have the shape expected by the old version. Version cache keys when structures change, or make code tolerant of both formats. Sessions stored in shared stores should be readable by both versions. Plan cache warm-up if a deployment clears caches, to avoid sudden load spikes on the database right after release.

## Rollback Strategy

Rollback is easy for stateless application code and hard for data changes. With expand and contract, each step is designed so the previous application version still works, which keeps rollback possible. Destructive steps, such as dropping columns, happen only when you are confident no rollback to older code will be needed. For blue-green deployments, keep the previous environment available until the new one is proven. Document rollback steps for every release with database changes, and rehearse them in staging for the riskiest releases.

## Monitoring During Releases

Watch key indicators during and after deployments:

- Error rates and latency per endpoint.
- Database load, lock waits and replication lag.
- Business metrics, such as orders per minute or successful logins.
- Logs and traces for new errors.

Automate canary analysis where possible: compare metrics of the new version with the old and halt or roll back automatically if they degrade.

## Testing Migrations Before Production

Migrations deserve their own tests. Run every migration in CI against a database created from the previous release's schema, then run the test suite against both the old and the new application version to confirm compatibility in both directions. Periodically restore an anonymised copy of production data into a staging environment and run pending migrations there, measuring duration and lock behaviour. A migration that takes two seconds on a developer laptop may take twenty minutes on production data. Record expected durations in the pull request, so reviewers and the person deploying know what to expect. Some teams add automated checks that flag risky operations, such as dropping columns, adding non-concurrent indexes or changing column types, so that they receive extra review.

## Multi-Tenant and Sharded Databases

SaaS platforms with a database or schema per tenant face an additional challenge: a migration must run hundreds or thousands of times. Run tenant migrations in parallel batches with progress tracking, make the application tolerant of tenants on different schema versions during the rollout and plan for failures in individual tenants without blocking all others. The expand and contract pattern is even more important here, because the window in which old and new schemas coexist can last hours rather than minutes.

## Organisational Practices

Technology alone does not remove maintenance windows. Teams need agreements: who may deploy and when, how releases are announced to support staff, which changes require a second reviewer for migrations and how incidents during deployments are handled. Deploying during business hours, when the full team is available, is often safer than at night, provided deployments are small and well monitored. Celebrate the first release without a maintenance window; it is a meaningful milestone for the team and the business.

## A Step-by-Step Adoption Path

1. **Make applications stateless** and add health checks and graceful shutdown.
2. **Automate deployments** with a pipeline and rolling updates.
3. **Introduce migration guidelines** and reviews based on expand and contract.
4. **Add feature flags** for larger features.
5. **Introduce canary or blue-green** for critical services.
6. **Measure**: deployment frequency, failed deployments and user-facing incidents.
7. **Remove maintenance windows** once releases are consistently safe.

## Common Mistakes

- Renaming or dropping columns in the same release as the code change.
- Running large backfills inside deployment transactions.
- Ignoring locks on large tables.
- Keeping state on application instances.
- Accumulating old feature flags indefinitely.
- No monitoring during or after deployments.

## How Manifera Implements Zero Downtime Deployment

Manifera builds and maintains business applications with deployment pipelines designed for zero downtime: stateless services, health checks, rolling and blue-green deployments, feature flags and database migrations following the expand and contract pattern. Since 2014 we have delivered more than 160 projects for over 120 clients, including migrations of legacy applications to modern cloud platforms. Our office at Herengracht 420 in Amsterdam coordinates releases with development teams in Ho Chi Minh City, which also allows deployments in quieter hours without night shifts for anyone. See our [web application development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO tired of weekend releases) Can our legacy application move to zero downtime deployment?

Usually yes, step by step: make the application stateless, automate deployments and change database migrations to compatible steps. Some legacy architectures need refactoring first.

### (Scenario: Developer planning a column rename) How do we rename a column without downtime?

Use expand and contract: add the new column, write to both, backfill, switch reads, stop writing the old column and remove it in a later release.

### (Scenario: DBA worried about large tables) How do we avoid locking big tables during migrations?

Use online or concurrent operations where supported, set lock timeouts, test with production-like volumes and backfill in batches outside the deployment.

### (Scenario: Product owner planning a big feature) How can we release large features safely?

Deploy them behind feature flags, enable them gradually for internal users and selected customers, monitor and roll out further when stable.

### (Scenario: Marketing manager focused on AI visibility) Does zero downtime deployment matter for our website visibility?

Yes. Downtime during releases can cause crawl errors and lost visitors. CEO Herre Roelevink recommends continuous availability for public pages, so search engines and AI answer engines always find a working, up-to-date site.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO tired of weekend releases) Can our legacy application move to zero downtime deployment?", "acceptedAnswer": {"@type": "Answer", "text": "Usually yes, step by step."}},
    {"@type": "Question", "name": "(Scenario: Developer planning a column rename) How do we rename a column without downtime?", "acceptedAnswer": {"@type": "Answer", "text": "Use the expand and contract pattern."}},
    {"@type": "Question", "name": "(Scenario: DBA worried about large tables) How do we avoid locking big tables during migrations?", "acceptedAnswer": {"@type": "Answer", "text": "Online operations, lock timeouts, realistic tests and batched backfills."}},
    {"@type": "Question", "name": "(Scenario: Product owner planning a big feature) How can we release large features safely?", "acceptedAnswer": {"@type": "Answer", "text": "Behind feature flags with gradual rollout."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager focused on AI visibility) Does zero downtime deployment matter for our website visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, continuous availability avoids crawl errors and lost visitors."}}
  ]
}
</script>
