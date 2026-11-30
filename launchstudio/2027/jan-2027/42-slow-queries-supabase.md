---
Title: "Slow Queries in Supabase: Finding Them With pg_stat_statements and EXPLAIN"
Keywords: slow queries in supabase, supabase slow query, pg_stat_statements supabase, explain analyze postgres, supabase rls performance, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# Slow Queries in Supabase: Finding Them With pg_stat_statements and EXPLAIN

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Slow Queries in Supabase: Finding Them With pg_stat_statements and EXPLAIN",
  "description": "A hands-on guide to diagnosing and fixing slow database queries in Supabase apps built with Lovable, Bolt or Cursor: finding the worst queries with pg_stat_statements and the dashboard's query performance tools, reading EXPLAIN ANALYZE output, adding the right indexes, making Row Level Security policies fast, avoiding expensive counts and N+1 patterns, and keeping performance from degrading as data grows.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-21",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/slow-queries-supabase" },
  "citation": [
    { "@type": "CreativeWork", "name": "Supabase Docs: Query Optimization", "url": "https://supabase.com/docs/guides/database/query-optimization" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Row Level Security performance recommendations", "url": "https://supabase.com/docs/guides/database/postgres/row-level-security" },
    { "@type": "CreativeWork", "name": "PostgreSQL Documentation: Using EXPLAIN", "url": "https://www.postgresql.org/docs/current/using-explain.html" },
    { "@type": "CreativeWork", "name": "PostgreSQL Documentation: pg_stat_statements", "url": "https://www.postgresql.org/docs/current/pgstatstatements.html" }
  ]
}
</script>

Your Lovable or Bolt app was fast in the demo. Six months later, with real customers and real data, the dashboard takes four seconds to load, the planning page times out on Monday mornings and your Supabase project's CPU graph looks like a mountain range. The cause is rarely Supabase itself. It is almost always a handful of queries that worked fine with 200 rows and struggle with 200,000. Slow queries in Supabase are very fixable once you can see them.

This guide shows how to find the queries that matter, read what PostgreSQL is doing and apply the fixes that make the biggest difference, including the performance traps specific to Row Level Security.

## Key Takeaways

- **Measure before you optimise.** pg_stat_statements and Supabase's query performance tools show which queries consume the most time.
- **EXPLAIN ANALYZE shows why** a query is slow: sequential scans, bad estimates, expensive sorts or nested loops.
- **Most fixes are indexes**, especially on foreign keys and on columns used in filters, sorts and RLS policies.
- **RLS policies can dominate query time.** Write them so the user lookup runs once, and index the columns they use.
- **Avoid exact counts, unbounded selects and N+1 patterns** from the frontend.
- **Check again as data grows.** Performance is not a one-time task.

## Step 1: Find the Queries That Matter

Do not guess. PostgreSQL's pg_stat_statements extension records statistics about every normalised query: how often it runs, total time, mean time and rows returned. The PostgreSQL documentation describes the views and columns. Supabase's query optimisation documentation explains how to use these statistics and the dashboard's query performance reports to find slow and frequent queries.

Sort by **total execution time**, not just mean time. A query that takes 30 milliseconds but runs 200,000 times a day costs far more than one that takes 2 seconds once a day. The top five queries by total time usually account for most of the load.

Also look at queries with high mean time that run on important pages, because those are what users feel.

## Step 2: Reproduce and EXPLAIN

Take the slow query, fill in realistic parameters and run it with `EXPLAIN (ANALYZE, BUFFERS)` in the SQL editor, preferably on a staging copy with realistic data. PostgreSQL's documentation on EXPLAIN explains how to read the output. Things to look for:

- **Seq Scan on a large table**: PostgreSQL reads every row. Often a missing index.
- **Rows estimated versus actual**: large differences mean the planner is guessing badly, sometimes fixed by analysing the table or adjusting statistics.
- **Sort with external merge**: sorting more data than fits in memory, often fixed by an index matching the sort.
- **Nested Loop with many iterations**: a join running an inner lookup thousands of times without an index.
- **Filter removing most rows**: the query reads far more than it returns.
- **Time spent in policy functions**: a sign that RLS is the bottleneck.

Remember that queries from your app run with the user's role and RLS policies. To reproduce realistically, test as the `authenticated` role with a user's claims, not as a superuser who bypasses RLS.

## Step 3: Add the Right Indexes

Indexes are the most common fix. Typical candidates in AI-built schemas:

| Pattern | Index |
| --- | --- |
| Foreign keys such as `organisation_id`, `project_id` | B-tree index on the foreign key column |
| Filter plus sort, such as organisation's jobs by date | Composite index `(organisation_id, scheduled_at)` |
| Status filters on large tables | Partial index, such as `WHERE status = 'open'` |
| Case-insensitive search with `ILIKE '%term%'` | Trigram index with the `pg_trgm` extension |
| Full-text search | GIN index on a `tsvector` column |
| JSON field lookups | GIN or expression index on the specific key |

PostgreSQL does not automatically index foreign key columns. AI tools create the foreign key constraint and rarely the index, so joins and RLS checks on those columns become sequential scans as tables grow.

Add indexes one at a time, measure the effect and remove indexes that are not used. Every index has a cost on writes and storage. Supabase offers index suggestion tooling that can help identify candidates.

## Step 4: Make Row Level Security Fast

RLS policies run for every row the query considers. A policy that is slow per row multiplies across the table. Supabase's RLS documentation includes performance recommendations, including:

- **Wrap auth functions in a subquery**: writing `(select auth.uid())` instead of `auth.uid()` in a policy lets PostgreSQL evaluate it once per query instead of once per row.
- **Index columns used in policies**, such as `user_id` or `organisation_id`.
- **Avoid joins inside policies where possible**; use security definer functions that return the user's organisation IDs, carefully written, or store denormalised ownership columns.
- **Add filters in the query as well**, such as `.eq('organisation_id', orgId)`, so the planner can use indexes rather than relying only on the policy.
- **Specify roles** in policies, so they are not evaluated for roles they do not apply to.

In apps with team or organisation membership, a policy like "user can read rows where the organisation is one of their memberships" is where most RLS performance problems live. Make the membership lookup efficient and indexed.

## Step 5: Fix What the Frontend Asks For

Many slow queries are generated by how the frontend uses the Supabase client:

**Selecting everything.** `select('*')` with nested relations returns columns and rows the page does not need. Select only the fields required.

**Exact counts on large tables.** Requesting an exact count forces PostgreSQL to count every visible row, which with RLS can be expensive. For pagination indicators, planned or estimated counts are often enough, or show "more results" without a total.

**N+1 queries.** A list page that fetches 50 items, then runs a separate query per item for related data, makes 51 round trips. Fetch related data in one query with a join or a view.

**Offset pagination on large tables.** `range(10000, 10050)` makes PostgreSQL skip 10,000 rows. Use keyset pagination based on a sorted column for deep pages.

**Polling.** Components that re-fetch every few seconds multiply load. Use realtime subscriptions where appropriate, or poll less often.

**Re-renders triggering refetches.** React effects with unstable dependencies can run the same query many times.

## Step 6: Move Heavy Work Off the Request Path

Reports, dashboards with aggregates and exports often run large queries on demand. Options:

- **Materialised views** refreshed on a schedule for dashboards that do not need second-by-second accuracy.
- **Summary tables** updated by triggers or jobs.
- **Background jobs** for exports and heavy reports, notifying the user when ready.
- **Caching** of results that many users request.

## Realtime and Edge Functions Add Load Too

Supabase Realtime subscriptions and Edge Functions also generate database work. Subscriptions on large tables with broad filters, or functions that run several queries per invocation without reusing results, add up quickly. Check which tables have realtime enabled and whether every subscribed screen really needs live updates.

## Step 7: Check Connections and Plan Size

Some slowness is not query design but capacity: too many connections from serverless functions, or a compute size too small for your workload. Use the connection pooler for serverless environments and check CPU, memory and IO in the Supabase dashboard. Upgrading compute helps when queries are already efficient; it hides problems when they are not.

## A Worked Example

A planning page lists today's jobs for an organisation with their customer, location and assigned worker. The query took 2.8 seconds. EXPLAIN ANALYZE showed:

1. A sequential scan on `jobs`, 400,000 rows, filtered to 60.
2. The RLS policy calling `auth.uid()` per row and joining memberships per row.
3. Three nested lookups per job for customer, location and worker, each without an index on the foreign key.

Fixes: a composite index on `(organisation_id, scheduled_date)`, the policy rewritten to use `(select auth.uid())` and a function returning the user's organisation IDs, indexes on the three foreign keys and an explicit organisation filter in the query. Result: under 40 milliseconds.

## Writes Can Be Slow Too

Most attention goes to reads, but slow inserts and updates also hurt, especially during imports or busy periods. Common causes in AI-built schemas:

- **Too many indexes** on a heavily written table, each of which must be updated on every write.
- **Triggers** that run expensive work per row, such as recalculating totals for the whole organisation.
- **Large JSON columns** rewritten completely for small changes.
- **Long transactions** that hold locks while waiting for external API calls.
- **Row-by-row imports** from the frontend instead of batched inserts on the server.

Keep triggers small, do heavy recalculation in background jobs, batch imports and never call external services inside a database transaction.

## Testing Performance Before Customers Do

You do not need a load-testing lab. A practical approach:

1. Create a staging project with data volumes you expect in a year, using a seed script that generates realistic records per organisation.
2. Log in as a user from a large test organisation and use the key pages, measuring response times in the browser's network tab.
3. Run the top queries with EXPLAIN on that data.
4. Repeat after major features.

The first time you do this, you will usually find two or three problems that would have reached customers within months.

## Keeping It Fast

- Review the top queries by total time monthly.
- Seed staging with realistic data volumes and test new features there.
- Add a performance check for key pages to your release routine.
- Give your AI tool project rules: "Index foreign keys. Select only needed columns. Use (select auth.uid()) in RLS policies. Avoid exact counts on large tables."

## How LaunchStudio Helps

In a Launch Ready project, we analyse pg_stat_statements and the query performance reports, run EXPLAIN on the worst offenders, add and prune indexes, rewrite RLS policies for performance without weakening security, fix frontend query patterns, move heavy reports to views or jobs and leave you with a monthly check routine and AI project rules.

Behind LaunchStudio is Manifera's team of 120+ seasoned engineers, with deep PostgreSQL experience from more than a decade of enterprise projects. Meet us at Herengracht 420 in Amsterdam; database work is done at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Explore [Manifera's technology stack](https://www.manifera.com/about-us/manifera-technologies/) or [send us your app link](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: A Planning App That Slowed Down Every Harvest

Dirk Jan Wolters built a job-planning app for agricultural contractors around Ede and the Gelderse Vallei in Lovable with Supabase. Contractors plan mowing, spraying and harvesting jobs for farmers, assign drivers and machines and track hours. In the first season everything was fast. In the second, with three years of job history and a dozen new contractors, the planning page took up to six seconds during the busy morning planning hour, and drivers' phones showed spinning loaders in the field.

LaunchStudio's analysis of pg_stat_statements showed that two queries accounted for most database time: the planning board query and a job count shown in the navigation. EXPLAIN revealed sequential scans on a jobs table of more than 300,000 rows, RLS policies calling `auth.uid()` per row with a join on memberships, no indexes on six foreign keys and an exact count recalculated on every navigation. The drivers' app fetched each job's field and machine separately, producing dozens of queries per screen.

The team added composite indexes on organisation and planned date, indexes on all foreign keys and a partial index for open jobs. RLS policies were rewritten with `(select auth.uid())` and a stable function returning the user's organisations, verified to enforce the same access as before. The navigation count now uses an estimate, the planning board selects only needed columns and the drivers' app fetches jobs with related fields and machines in one query. A weekly materialised view powers the hours report. Lovable project rules now include the indexing and RLS guidelines.

**Result:** The planning page loads in under half a second during the morning peak, and database CPU dropped by roughly two thirds, allowing Dirk Jan to postpone a compute upgrade. Drivers stopped reporting loading problems in the field.

> *"I was about to pay for a bigger database. It turned out a few missing indexes and one line in my security rules were doing all the damage."*
> - **Dirk Jan Wolters, Founder, Loonwerkplanner (Ede)**

**Cost & Timeline:** €2,350 Launch Ready project, completed in 6 working days.

## Frequently Asked Questions

### How do I find slow queries in Supabase?

Use pg_stat_statements and the query performance tools in the Supabase dashboard to list queries by total and mean execution time. Then reproduce the worst ones with EXPLAIN ANALYZE, as the authenticated role, to see where time is spent.

### Why are my RLS policies slow?

Common causes are calling auth functions per row, joins inside policies and missing indexes on columns used in policies. Wrapping auth calls in a subquery, indexing policy columns and adding explicit filters in queries usually helps a lot.

### Should I just upgrade my Supabase compute?

Only after fixing inefficient queries. More compute helps efficient workloads scale; it rarely fixes sequential scans on growing tables and often just postpones the problem at a higher price.

### How does Manifera approach database performance in large projects?

Manifera's engineers measure query statistics, review execution plans, index deliberately and design data access patterns that scale, as part of regular maintenance. LaunchStudio brings the same practice to founders' Supabase projects.

### Does database performance affect SEO and AI visibility?

Yes, indirectly. Slow server responses hurt page speed and user experience, which affect search performance and how often pages are crawled. CEO Herre Roelevink points out that fast, reliable pages are also what AI answer engines prefer to fetch and cite.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How do I find slow queries in Supabase?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use pg_stat_statements and query performance tools, then EXPLAIN ANALYZE the worst queries." }
    },
    {
      "@type": "Question",
      "name": "Why are my RLS policies slow?",
      "acceptedAnswer": { "@type": "Answer", "text": "Per-row auth calls, joins in policies and missing indexes; wrap auth calls and index policy columns." }
    },
    {
      "@type": "Question",
      "name": "Should I just upgrade my Supabase compute?",
      "acceptedAnswer": { "@type": "Answer", "text": "Only after fixing inefficient queries." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach database performance in large projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "Measuring query statistics, reviewing plans and indexing deliberately." }
    },
    {
      "@type": "Question",
      "name": "Does database performance affect SEO and AI visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through page speed, crawling and user experience." }
    }
  ]
}
</script>
