---
title: "PostgreSQL Partitioning: When and How to Split Large Tables"
keywords: "postgresql partitioning, postgres table partitioning, declarative partitioning, partition pruning, large table performance postgresql"
buyer_stage: "Consideration"
target_persona: "Lead Developer / Database Engineer Managing Fast-Growing PostgreSQL Tables"
---

# PostgreSQL Partitioning: When and How to Split Large Tables

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "PostgreSQL Partitioning: When and How to Split Large Tables",
  "description": "A practical guide to PostgreSQL partitioning: what declarative partitioning is, when it pays off, range, list and hash partitioning, choosing the partition key, partition pruning, primary key and unique constraint limitations, the number of partitions, attaching and detaching partitions for retention, migrating an existing large table, automation, monitoring and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-08",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/postgresql-table-partitioning"},
  "about": [{"@type": "Thing", "name": "PostgreSQL"}, {"@type": "Thing", "name": "Table partitioning"}, {"@type": "Thing", "name": "Database performance"}],
  "citation": [
    {"@type": "CreativeWork", "name": "PostgreSQL documentation: Table Partitioning", "url": "https://www.postgresql.org/docs/current/ddl-partitioning.html"},
    {"@type": "CreativeWork", "name": "PostgreSQL Versioning Policy", "url": "https://www.postgresql.org/support/versioning/"}
  ]
}
</script>

A Dutch energy services company collects readings from smart meters and installations at customer sites. Its PostgreSQL events table grows by tens of millions of rows per month and has become the bottleneck of the platform. Dashboards that show the last week of data are slowing down, the nightly job that deletes data older than three years runs for hours and generates heavy vacuum load, and index maintenance takes longer every month. The lead developer is considering partitioning the table, but wants to understand what it solves, what it does not solve and how to migrate a live table without downtime.

PostgreSQL has supported declarative partitioning for years, and it is one of the most effective tools for managing very large tables. Used wrongly, it adds complexity without benefits. This guide explains when PostgreSQL partitioning makes sense and how to design and introduce it.

## Key Takeaways

- **Partitioning splits one logical table into smaller physical pieces**, while applications keep querying the parent table.
- **The benefits are real but conditional**: faster queries when most access hits few partitions, and very fast bulk deletion by dropping or detaching partitions.
- **The PostgreSQL documentation gives a rule of thumb**: partitioning is normally worthwhile when a table's size would exceed the database server's physical memory.
- **Range, list and hash partitioning** are built in; time-based range partitioning is the most common for event and log data.
- **The partition key is the critical decision**: it should match the columns in most WHERE clauses and the way data is removed.
- **Primary keys and unique constraints must include the partition key columns**, which often affects data model design.
- **Too many partitions** increase planning time and memory use; too few leave indexes large.

## What Partitioning Is

The PostgreSQL documentation defines partitioning as splitting what is logically one large table into smaller physical pieces. With declarative partitioning, you declare a partitioned table with a partitioning method and a partition key. The partitioned table itself is a virtual table with no storage of its own; data lives in partitions, which are otherwise ordinary tables associated with the parent. Rows inserted into the partitioned table are routed automatically to the correct partition. Updating the partition key of a row moves it to another partition if needed. Partitions can themselves be partitioned, called sub-partitioning.

For applications, the partitioned table behaves like a normal table: queries, inserts and updates target the parent.

## The Benefits, According to the Documentation

The PostgreSQL documentation lists several benefits:

- **Query performance** can improve dramatically when most heavily accessed rows are in one or a few partitions. Partitioning effectively substitutes for the upper levels of indexes, making it more likely that heavily used index parts fit in memory.
- **Sequential scans of a single partition** can outperform index scans across the whole table when queries access a large share of that partition.
- **Bulk loads and deletes** can be done by adding or removing partitions. Dropping a partition or detaching it is far faster than a bulk DELETE and avoids the VACUUM overhead a bulk delete causes.
- **Seldom-used data** can be moved to cheaper, slower storage.

The documentation adds an important caveat: these benefits are normally worthwhile only when a table would otherwise be very large, with the rule of thumb that the table should exceed the physical memory of the database server.

## When Partitioning Is Not the Answer

Partitioning is not a general performance fix. It helps little when:

- Queries do not filter on the partition key, so all partitions must be scanned.
- The table is moderately sized and fits comfortably in memory.
- The real problem is missing indexes, inefficient queries or insufficient hardware.
- Access is spread evenly across all data with no natural hot subset.

Before partitioning, check query plans, indexes and configuration. Partitioning a table with poor queries gives you many smaller tables with poor queries.

## Partitioning Methods

PostgreSQL offers three built-in methods:

| Method | How it works | Typical use |
|---|---|---|
| Range | Ranges of a key column, inclusive lower bound and exclusive upper bound | Time-series, events, logs, orders by date |
| List | Explicit values per partition | Regions, tenants with known values, categories |
| Hash | Modulus and remainder of the hash of the key | Even distribution when there is no natural range or list |

The documentation explains that range bounds are inclusive at the lower end and exclusive at the upper end: if one partition covers 1 to 10 and the next 10 to 20, the value 10 belongs to the second. For other forms of partitioning, older methods such as inheritance and UNION ALL views remain possible but lack some performance benefits of declarative partitioning.

## Choosing the Partition Key

The documentation calls the partition key one of the most critical design decisions. Its guidance:

- Often the best choice is the column or columns that most commonly appear in WHERE clauses, so that partitions can be pruned.
- Requirements for primary keys or unique constraints may force other choices.
- Data removal matters: design partitions so data removed together sits in one partition, because a whole partition can be detached quickly.
- Consider future changes. The documentation's example: one partition per customer may work with a few large customers, but becomes impractical with many small ones; hash partitioning with a reasonable number of partitions may be better.

For the energy company, the reading timestamp is the obvious key: dashboards filter on recent time windows, and retention removes the oldest month.

## Partition Pruning

Partition pruning is what makes partitioning fast. The documentation describes it as a query optimisation in which the planner examines partition definitions and excludes partitions that cannot contain matching rows. With pruning enabled, which is the default, a query for data after a given date only scans the relevant partitions. Use EXPLAIN to verify that queries prune as expected.

Pruning requires queries that filter on the partition key in a way the planner can use. Queries that wrap the key in functions, or filter on other columns only, may scan every partition. Review the most important queries when designing the key.

## Constraints and Indexes

Partitioning brings constraints that affect data model design. The documentation states that a unique or primary key constraint on a partitioned table must include all partition key columns, and the partition key must not include expressions or function calls. The reason: each partition's index can only enforce uniqueness within that partition, so the partition structure itself must prevent duplicates across partitions.

For an events table partitioned by timestamp, this means the primary key must include the timestamp, for example a composite key of event ID and timestamp. Foreign keys referencing the table must then reference the composite key. Discuss this early, because it affects related tables and application code.

Partitions may have their own indexes, constraints and defaults, according to the documentation, but they cannot have columns not present in the parent. Indexes created on the partitioned table are created on each partition.

## How Many Partitions?

The documentation warns in both directions. Too few partitions may leave indexes too large and data locality poor, resulting in low cache hit ratios. Too many partitions can mean longer query planning times and higher memory use during planning and execution. Practical guidance:

- Choose a granularity that matches queries and retention, such as monthly or weekly partitions for event data.
- Avoid daily partitions for many years of data unless queries and volumes justify it.
- Use sub-partitioning only when individual partitions become too large.
- Revisit the design as volumes grow.

## Retention With Attach and Detach

One of the biggest operational wins is data retention. Instead of deleting millions of rows, you drop or detach the oldest partition. The documentation describes two forms of detaching: a regular DETACH PARTITION, which requires an ACCESS EXCLUSIVE lock on the parent table, and DETACH PARTITION CONCURRENTLY, which only requires a SHARE UPDATE EXCLUSIVE lock, with some restrictions. After detaching, the data can be backed up, aggregated or archived before being dropped.

Similarly, new partitions are created ahead of time, or existing tables are attached as partitions. When attaching, the documentation recommends creating a CHECK constraint matching the partition bounds on the table first, so PostgreSQL does not need to scan it to validate the data. If a DEFAULT partition exists, a CHECK constraint excluding the new partition's range avoids scanning the default partition.

## The Default Partition

A default partition catches rows that fit no other partition. It prevents insert failures when, for example, the next month's partition was not created in time. However, rows piling up in the default partition indicate a problem, and attaching new partitions requires checking the default partition. Monitor it and keep it empty in normal operation.

## Migrating an Existing Large Table

The documentation states that a regular table cannot be turned into a partitioned table directly, and vice versa. It is, however, possible to attach an existing table as a partition. A common migration approach for live systems:

1. Create a new partitioned table with the desired key, constraints and indexes.
2. Attach the existing table as a partition covering historical data, after adding a CHECK constraint that matches its range, or copy data into new partitions in batches.
3. Route new writes to the partitioned table, for example by renaming tables in a short maintenance window or using a view.
4. Gradually move historical data into properly sized partitions, if needed.
5. Update primary keys, foreign keys and application queries to the new structure.
6. Verify performance and remove temporary structures.

Test the whole procedure on a production-sized copy, including the timing of each step and the locks it takes.

## Partitioning and Multi-Tenant Applications

SaaS platforms often consider partitioning by tenant. List partitioning per tenant gives strong data locality and makes removing a departing tenant trivial, but the documentation's warning about future changes applies directly: a partitioning scheme that works for twenty large customers becomes unmanageable with thousands of small ones. Hash partitioning on the tenant identifier with a fixed, reasonable number of partitions distributes data evenly and keeps the number of partitions under control, at the cost of losing per-tenant removal by dropping a partition. A hybrid is possible: dedicated list partitions for a few very large tenants and a hash-partitioned default group for the rest, but this adds complexity that must be justified by real volumes.

## Testing a Partitioning Design Before Committing

Partitioning decisions are expensive to reverse, so validate them first:

- Load a production-sized copy of the data into the proposed design.
- Run the most important queries and compare plans and timings with the current table.
- Measure planning time with the expected number of partitions after several years.
- Simulate retention by detaching and dropping partitions under load.
- Test inserts at peak rates and confirm routing overhead is acceptable.
- Run the application test suite to catch constraint and key changes.

A few days of testing can prevent a design that looks elegant on paper but performs worse for the queries that matter most.

## Automating Partition Management

Partitions for future periods must exist before data arrives, and old partitions must be removed on schedule. Automate both with a scheduled job or a partition management extension, and monitor the result: alert when future partitions are missing, when the default partition receives rows or when retention jobs fail. Manual partition management is a reliable source of incidents.

## Partitioning and Upgrades

Partitioning features have improved across PostgreSQL releases. The PostgreSQL project supports each major version for five years after its initial release, according to its versioning policy, and releases a new major version about once a year. Running a supported, recent version ensures you benefit from improvements and security fixes; check the release notes of your version for partitioning-related behaviour.

## Alternatives and Complements

Partitioning is one of several tools for large data volumes:

- **Better indexing**, including partial and BRIN indexes for naturally ordered data.
- **Summary tables or materialised views** for dashboards, so they do not scan raw data.
- **Archiving** old data to cheaper storage or a data warehouse.
- **Time-series extensions** that automate partitioning for time-based data.
- **Read replicas** for reporting load.

Often the best result combines partitioning with summary tables for dashboards and archiving for old data.

## Monitoring After Partitioning

After the change, monitor query plans of key queries to confirm pruning, planning times, the size and number of partitions, autovacuum activity per partition and the behaviour of retention jobs. Compare dashboard response times and maintenance durations with the baseline measured before the migration, so the benefit is demonstrated rather than assumed.

## A Worked Example: Three Years of Meter Readings

Return to the energy company. Analysis shows that most queries filter on the reading timestamp and touch the last few weeks, and that retention removes data older than three years. The team designs monthly range partitions on the timestamp, changes the primary key to include the timestamp and creates partitions automatically three months ahead. The existing table is attached as a historical partition with a matching CHECK constraint, and new data flows into monthly partitions. The nightly delete job is replaced by detaching and dropping the oldest monthly partition, which takes seconds instead of hours and no longer generates vacuum load. Dashboards are backed by daily summary tables. Query plans confirm pruning on all key queries.

## Common Mistakes

- Partitioning a table that is not large enough to benefit.
- Choosing a partition key that does not appear in most queries.
- Ignoring the primary key and unique constraint requirements.
- Creating thousands of tiny partitions.
- Forgetting to create future partitions, causing failed inserts or a full default partition.
- Migrating a live table without testing locks and timings on a realistic copy.
- Expecting partitioning to fix inefficient queries.

## How Manifera Scales PostgreSQL Databases

Manifera helps companies scale PostgreSQL: query and index analysis, partitioning design, zero-downtime migrations of large tables, retention automation, summary tables and monitoring. Our engineers in Ho Chi Minh City design and implement these improvements in the products we build and maintain, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Lead developer) When is a table large enough to partition?

The PostgreSQL documentation's rule of thumb is when the table would exceed the server's physical memory, and queries or retention can benefit from the partition key.

### (Scenario: Developer) Do we need to change our queries?

Usually not structurally, but queries must filter on the partition key to benefit from pruning. Verify with EXPLAIN.

### (Scenario: Architect) Why must our primary key change?

Unique and primary key constraints on a partitioned table must include all partition key columns, because uniqueness is enforced per partition.

### (Scenario: DBA) How do we delete old data efficiently?

Design partitions around retention and detach or drop whole partitions instead of running bulk deletes.

### (Scenario: CTO) Can we partition a live table without downtime?

Mostly. Attach the existing table as a partition, route new writes to the partitioned table and move data gradually, after testing on a realistic copy.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Lead developer) When is a table large enough to partition?", "acceptedAnswer": {"@type": "Answer", "text": "Rule of thumb: when it would exceed the server's physical memory."}},
    {"@type": "Question", "name": "(Scenario: Developer) Do we need to change our queries?", "acceptedAnswer": {"@type": "Answer", "text": "Queries must filter on the partition key to benefit from pruning."}},
    {"@type": "Question", "name": "(Scenario: Architect) Why must our primary key change?", "acceptedAnswer": {"@type": "Answer", "text": "Unique constraints must include all partition key columns."}},
    {"@type": "Question", "name": "(Scenario: DBA) How do we delete old data efficiently?", "acceptedAnswer": {"@type": "Answer", "text": "Detach or drop whole partitions instead of bulk deletes."}},
    {"@type": "Question", "name": "(Scenario: CTO) Can we partition a live table without downtime?", "acceptedAnswer": {"@type": "Answer", "text": "Mostly, by attaching the existing table and migrating gradually."}}
  ]
}
</script>
