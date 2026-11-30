---
title: "PostgreSQL Performance Tuning: Finding and Fixing Slow Queries in Business Applications"
keywords: "postgresql performance tuning, slow query postgresql, postgresql index optimization, pg_stat_statements, postgresql consulting"
buyer_stage: "Consideration"
target_persona: "CTO / Lead Developer"
---

# PostgreSQL Performance Tuning: Finding and Fixing Slow Queries in Business Applications

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "PostgreSQL Performance Tuning: Finding and Fixing Slow Queries in Business Applications",
  "description": "A hands-on guide to PostgreSQL performance tuning for business applications: measuring before tuning, pg_stat_statements, reading EXPLAIN ANALYZE, indexing strategies, common query anti-patterns from ORMs, vacuum and bloat, configuration parameters for memory and checkpoints, connection pooling, partitioning, read replicas, monitoring, managed cloud databases and a tuning workflow.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-11",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/postgresql-performance-tuning"},
  "about": [{"@type": "SoftwareApplication", "name": "PostgreSQL"}, {"@type": "Thing", "name": "Database performance tuning"}],
  "citation": [
    {"@type": "CreativeWork", "name": "PostgreSQL: Performance Tips", "url": "https://www.postgresql.org/docs/current/performance-tips.html"},
    {"@type": "CreativeWork", "name": "PostgreSQL: Using EXPLAIN", "url": "https://www.postgresql.org/docs/current/using-explain.html"},
    {"@type": "CreativeWork", "name": "PostgreSQL: pg_stat_statements", "url": "https://www.postgresql.org/docs/current/pgstatstatements.html"},
    {"@type": "CreativeWork", "name": "PostgreSQL: Indexes", "url": "https://www.postgresql.org/docs/current/indexes.html"},
    {"@type": "CreativeWork", "name": "PostgreSQL: Routine Vacuuming", "url": "https://www.postgresql.org/docs/current/routine-vacuuming.html"},
    {"@type": "CreativeWork", "name": "PostgreSQL: Resource Consumption", "url": "https://www.postgresql.org/docs/current/runtime-config-resource.html"},
    {"@type": "CreativeWork", "name": "PgBouncer", "url": "https://www.pgbouncer.org/"}
  ]
}
</script>

What if the order overview that takes eight seconds to load could open in two hundred milliseconds, without a new server, a new database or a rewrite? In many business applications built on PostgreSQL, that is not wishful thinking. The database is rarely slow by nature. It is slow because a handful of queries scan millions of rows they do not need, because an ORM fires hundreds of small queries for one screen, because tables are bloated by years of updates or because the configuration still uses defaults intended for a small machine.

PostgreSQL is one of the most capable open-source databases available, used for everything from small internal tools to large SaaS platforms. Its performance tooling is excellent, if you know where to look. This guide walks through a practical tuning approach for business applications: measure first, find the queries that matter, understand their plans, fix them with indexes and better queries, keep the database healthy and only then adjust configuration and architecture.

## Key Takeaways

- **Measure before tuning.** pg_stat_statements shows which queries consume the most time in total, which is where to start.
- **EXPLAIN ANALYZE reveals why a query is slow**: sequential scans, bad estimates, expensive sorts or nested loops over many rows.
- **Indexes fix most problems**, but the right index depends on filter, join and sort patterns. Too many indexes slow down writes.
- **ORM anti-patterns** such as N+1 queries and loading entire tables are common causes of slowness.
- **Vacuum and statistics** keep PostgreSQL healthy; neglected maintenance causes bloat and bad plans.
- **Configuration and hardware come after query fixes**, not before.

## Start With Measurement

Performance work without measurement is guessing. Begin by collecting:

- **Application-level metrics**: response times per endpoint or screen, especially slow percentiles.
- **Database query statistics**: which queries run most often and which consume the most time.
- **System metrics**: CPU, memory, disk I/O and connections on the database server.

The pg_stat_statements extension, described in the PostgreSQL documentation, records statistics for every normalised query: number of calls, total and mean execution time, rows returned and buffer usage. Enabling it is usually the first step:

```sql
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;

SELECT query, calls, total_exec_time, mean_exec_time, rows
FROM pg_stat_statements
ORDER BY total_exec_time DESC
LIMIT 20;
```

Sort by total execution time, not only mean time. A query that takes 5 milliseconds but runs two million times per day may cost more than a report query that takes 10 seconds once per hour. Both deserve attention, but for different reasons.

## Reading Query Plans With EXPLAIN ANALYZE

Once you know which queries matter, understand how PostgreSQL executes them. EXPLAIN shows the planned execution; EXPLAIN ANALYZE runs the query and shows actual times and row counts, as described in the "Using EXPLAIN" documentation. Adding BUFFERS shows how much data was read from cache or disk.

```sql
EXPLAIN (ANALYZE, BUFFERS)
SELECT o.id, o.order_date, c.name
FROM orders o
JOIN customers c ON c.id = o.customer_id
WHERE o.status = 'open'
  AND o.order_date >= now() - interval '30 days'
ORDER BY o.order_date DESC
LIMIT 50;
```

What to look for:

- **Sequential scans on large tables** where only a small fraction of rows is needed.
- **Large differences between estimated and actual rows**, which indicate outdated statistics or correlations the planner cannot see.
- **Sorts and hashes spilling to disk**, shown as external sorts, suggesting insufficient work memory or a missing index that would provide sorted output.
- **Nested loops over many rows**, where a hash join or a better index would be faster.
- **High buffer reads**, showing that the query touches much more data than it returns.

Run EXPLAIN ANALYZE on realistic data volumes. A plan on a test database with a thousand rows says little about production with ten million.

## Indexing Strategies

Indexes are the most powerful tuning tool. The PostgreSQL indexes documentation covers the available types and their uses. For business applications, the most relevant considerations are:

### B-tree Indexes for Filters, Joins and Sorting

The default B-tree index supports equality and range conditions and ordering. Multi-column indexes help when queries filter on several columns, with column order mattering: put columns used for equality first, then range or sort columns.

```sql
CREATE INDEX CONCURRENTLY idx_orders_status_date
ON orders (status, order_date DESC);
```

This index supports the example query above: filtering on status, then reading the most recent orders in order, stopping after 50 rows.

### Partial Indexes

When queries focus on a subset of rows, such as open orders or active customers, a partial index is smaller and faster:

```sql
CREATE INDEX CONCURRENTLY idx_orders_open_date
ON orders (order_date DESC)
WHERE status = 'open';
```

### Covering Indexes

Including additional columns lets PostgreSQL answer queries from the index alone, through index-only scans, when the visibility map allows.

### Indexes on Foreign Keys

PostgreSQL does not automatically index foreign key columns. Joins and deletes on parent tables benefit greatly from indexes on referencing columns.

### Specialised Index Types

GIN indexes support full-text search, JSONB containment and array operations; GiST and BRIN indexes serve geometric, range and very large append-only tables respectively.

### The Cost of Indexes

Every index slows down inserts and updates and uses storage. Review unused indexes periodically through index usage statistics and remove those that are never scanned. Create indexes concurrently in production to avoid locking writes.

## Common Query Anti-Patterns

Many performance problems originate in application code rather than in the database:

| Anti-pattern | Symptom | Fix |
| --- | --- | --- |
| N+1 queries | One query for a list, then one query per row | Eager loading, joins or batched queries |
| Loading whole tables | Application filters in memory | Filter and paginate in SQL |
| Offset pagination on large tables | Pages get slower further into results | Keyset pagination using indexed columns |
| Functions on indexed columns | Index not used for conditions like lower(email) | Expression indexes or normalised data |
| SELECT * | Unnecessary data transfer and no index-only scans | Select needed columns |
| Implicit type casts | Index ignored due to mismatched types | Use matching parameter types |
| Long transactions | Locks held, vacuum blocked | Keep transactions short |

ORMs make development faster but hide the SQL they generate. Log slow queries in development, review generated SQL for critical screens and use the ORM's eager loading features deliberately.

## Vacuum, Bloat and Statistics

PostgreSQL uses multiversion concurrency control: updates and deletes leave old row versions behind, which vacuum later cleans up. The routine vacuuming documentation explains why this matters:

- **Bloat**: without effective vacuuming, tables and indexes grow with dead rows, making scans slower and wasting cache.
- **Transaction ID wraparound protection**: vacuum must regularly freeze old rows to prevent serious problems.
- **Statistics**: autovacuum also runs ANALYZE, updating the statistics the planner uses for estimates.

Autovacuum is enabled by default, but its default thresholds may be too conservative for large, frequently updated tables. Tune autovacuum settings per table where needed, monitor dead tuple counts and table sizes, and avoid long-running transactions that prevent cleanup. For tables with skewed data, increasing the statistics target for specific columns improves estimates.

## Configuration Parameters That Matter

PostgreSQL's defaults are conservative so that it starts on small machines. The resource consumption documentation describes the parameters. Key settings for dedicated database servers:

| Parameter | Purpose | Typical approach |
| --- | --- | --- |
| shared_buffers | PostgreSQL's own cache | A meaningful share of RAM, commonly around a quarter on dedicated servers |
| effective_cache_size | Planner's assumption of total cache, including OS | Reflect available memory for caching |
| work_mem | Memory per sort or hash operation | Increase carefully; multiplied by concurrent operations |
| maintenance_work_mem | Memory for vacuum and index creation | Higher than work_mem |
| max_connections | Maximum client connections | Keep moderate; use pooling instead of raising |
| checkpoint and WAL settings | Write performance and recovery time | Tune for write-heavy workloads |
| random_page_cost | Planner's cost of random I/O | Lower for SSD storage |

Change one parameter at a time, measure the effect and document why. Managed cloud databases expose most of these through parameter groups or server parameters.

## Connection Pooling

Each PostgreSQL connection is a separate process with its own memory. Applications with many instances or serverless functions can open hundreds or thousands of connections, consuming memory and CPU. A connection pooler such as PgBouncer sits between application and database, multiplexing many client connections over a smaller number of database connections.

Pooling modes differ in compatibility: transaction pooling is efficient but restricts session-level features such as certain prepared statement uses or session variables. Test your application with the chosen mode. Many managed database services include built-in pooling options.

## Partitioning Large Tables

Tables with hundreds of millions of rows, such as events, logs, transactions or sensor readings, benefit from declarative partitioning, for example by month. Benefits:

- **Queries filtering on the partition key** scan only relevant partitions.
- **Maintenance** such as vacuum and index rebuilding runs per partition.
- **Data retention** becomes simple: drop old partitions instead of deleting rows.

Partitioning adds complexity, so use it where tables are large and access patterns align with the partition key.

## Read Replicas and Caching

When read load dominates, read replicas can offload reporting and read-heavy endpoints. Consider replication lag: data on replicas can be slightly behind, which matters for screens that show data the user just changed. Application-level caching, for example with Redis, reduces database load for frequently read, rarely changing data such as reference tables or product catalogues.

Both are useful, but they should not replace fixing inefficient queries. Scaling a bad query across replicas multiplies cost.

## Reporting Workloads

Heavy reports and analytics queries compete with transactional workloads. Options:

- **Run reports on a replica.**
- **Pre-aggregate** data in summary tables or materialised views, refreshed on a schedule.
- **Move analytics** to a dedicated data warehouse or analytics database.
- **Schedule heavy jobs** outside peak hours.

## Locking and Concurrency Problems

Not every slow request is caused by an inefficient query. Sometimes a fast query waits for a lock held by another transaction. Typical causes in business applications are long transactions that keep rows locked while the application calls an external service, schema changes that take strong locks on busy tables, batch jobs that update many rows in one transaction and explicit row locks used for workflows such as reserving stock. PostgreSQL's system views show which sessions are waiting and which session blocks them. Keep transactions short, never wait for network calls inside a transaction, process batch updates in smaller chunks and plan schema changes with lock-friendly techniques, such as creating indexes concurrently and adding columns without rewriting tables where possible. Setting a lock timeout for migrations prevents a schema change from blocking production traffic indefinitely.

## Multi-Tenant SaaS Considerations

In multi-tenant SaaS applications, a tenant identifier is part of almost every query. Indexes should usually start with the tenant column, followed by the columns used for filtering and sorting within a tenant, so that queries for one tenant do not scan data of others. Large tenants can distort statistics and plans: a query plan that is optimal for a small tenant may be poor for a tenant with millions of rows. Monitor query performance per tenant where possible, consider partitioning by tenant for very large ones and test performance with realistic data distributions, including your largest customers. Row-level security policies, if used for tenant isolation, also add conditions to queries, so include them in plan analysis.

## Upgrading PostgreSQL Versions

Newer PostgreSQL major versions regularly bring performance improvements in the planner, indexing, parallel query execution and vacuum. Staying on an old version means missing these gains, as well as eventually losing community support. Plan major version upgrades every year or two, test them with production-like data and a representative workload, and compare query plans before and after, because planner changes occasionally alter plans for the worse as well as for the better. Managed cloud services simplify the mechanics of upgrading, but the testing remains your responsibility. Capture the top queries and their plans before the upgrade, replay a realistic workload afterwards and compare, so any regression is found in staging rather than by users on Monday morning.

## A Short Case: The Slow Customer Overview

A wholesale portal's customer overview took several seconds for account managers. pg_stat_statements showed that the screen triggered one query for the customer list and then one query per customer to calculate open order totals, a classic N+1 pattern, plus an offset-paginated main query that slowed down on later pages. The team replaced the per-customer queries with a single aggregated query joined to the list, added a composite index on customer and order status, switched to keyset pagination and selected only the columns the screen displayed. The overview became fast enough that users stopped exporting it to spreadsheets, and database CPU usage dropped noticeably during office hours.

## Monitoring Continuously

Tuning is not a one-time project. Monitor:

- **Top queries** by total time from pg_stat_statements, reviewed weekly.
- **Slow query logs** with a threshold appropriate to your application.
- **Locks and blocked queries.**
- **Table and index bloat**, dead tuples and autovacuum activity.
- **Cache hit ratio, connections, replication lag and disk usage.**
- **Application response times**, linked to database metrics through tracing.

Alert on anomalies, such as a sudden increase in query time after a deployment.

## Managed Cloud Databases

Managed PostgreSQL services on Azure, AWS, Google Cloud and European providers handle backups, high availability, patching and monitoring. They do not tune your queries. Everything in this guide still applies. Pay attention to storage performance tiers, which can limit I/O, and to instance sizing, where memory often matters more than CPU.

## A Tuning Workflow

1. **Define the problem** in user terms: which screens or jobs are slow, and what is acceptable?
2. **Collect data**: application metrics, pg_stat_statements, slow query logs.
3. **Prioritise queries** by total time and user impact.
4. **Analyse plans** with EXPLAIN ANALYZE on production-like data.
5. **Fix**: indexes, query rewrites, ORM changes, statistics.
6. **Verify** improvement in test and production.
7. **Check maintenance**: vacuum, bloat, statistics.
8. **Tune configuration** where measurements justify it.
9. **Consider architecture**: pooling, replicas, partitioning, caching.
10. **Monitor and repeat.**

## Common Mistakes

- Upgrading hardware before fixing queries.
- Adding indexes for every column without measuring.
- Tuning on test data that is far smaller than production.
- Raising max_connections instead of using a pooler.
- Ignoring autovacuum and bloat.
- Changing many configuration parameters at once.
- Running schema migrations on busy tables during office hours without lock timeouts.
- Treating performance as a one-off project instead of a routine review of the top queries.

Most PostgreSQL performance problems are solved by understanding a small number of queries very well. The database gives you the tools; the discipline is to use them before reaching for bigger hardware.

## How Manifera Tunes PostgreSQL Applications

Manifera helps companies diagnose and fix performance problems in PostgreSQL-backed applications, from query analysis and indexing to ORM refactoring, vacuum tuning, connection pooling and architecture changes such as partitioning and read replicas. We combine database analysis with application profiling, because many database problems start in the code. Our engineers in Ho Chi Minh City work on performance improvements overnight European time, while our Amsterdam office at Herengracht 420 coordinates priorities with your team. Since 2014 we have delivered more than 160 projects for over 120 clients. See our [web app development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO facing slow screens) Where do we start when our PostgreSQL application is slow?

Enable pg_stat_statements, identify queries with the highest total execution time and user impact, and analyse them with EXPLAIN ANALYZE on production-like data before changing configuration or hardware.

### (Scenario: Lead developer using an ORM) Are ORMs bad for PostgreSQL performance?

Not inherently, but they can generate inefficient patterns such as N+1 queries and loading too much data. Review generated SQL for critical paths and use eager loading and projections deliberately.

### (Scenario: DevOps engineer) Should we increase max_connections?

Usually not. Use a connection pooler such as PgBouncer to serve many clients with fewer database connections, keeping memory use under control.

### (Scenario: Product owner planning growth) When should we consider partitioning?

When tables grow to very large sizes and queries consistently filter on a natural key such as date, or when you need efficient data retention by dropping old partitions.

### (Scenario: Marketing manager concerned about page speed) Does database performance affect our website?

Yes. Slow queries make pages slow, which hurts conversion and search visibility. CEO Herre Roelevink recommends monitoring key page response times together with database metrics, because fast pages are favoured by users, search engines and AI crawlers alike.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO facing slow screens) Where do we start when our PostgreSQL application is slow?", "acceptedAnswer": {"@type": "Answer", "text": "Enable pg_stat_statements, prioritise by total time and analyse with EXPLAIN ANALYZE."}},
    {"@type": "Question", "name": "(Scenario: Lead developer using an ORM) Are ORMs bad for PostgreSQL performance?", "acceptedAnswer": {"@type": "Answer", "text": "Not inherently; review generated SQL and avoid N+1 patterns."}},
    {"@type": "Question", "name": "(Scenario: DevOps engineer) Should we increase max_connections?", "acceptedAnswer": {"@type": "Answer", "text": "Usually not; use a connection pooler."}},
    {"@type": "Question", "name": "(Scenario: Product owner planning growth) When should we consider partitioning?", "acceptedAnswer": {"@type": "Answer", "text": "For very large tables filtered on a natural key or needing efficient retention."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager concerned about page speed) Does database performance affect our website?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, slow queries slow pages and hurt conversion and visibility."}}
  ]
}
</script>
