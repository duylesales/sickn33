---
Title: "SQL Interview Questions for Data Roles: 25 Questions From Basic Joins to Window Functions"
Keywords: sql interview questions, sql interview questions for data analysts, sql window functions interview, data scientist sql interview, sql practice for data jobs, OnlyAIJobs
Buyer Stage: Decision
Target Persona: A (Student or recent graduate)
Content Format: Interview Guide
---

# SQL Interview Questions for Data Roles: 25 Questions From Basic Joins to Window Functions

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SQL Interview Questions for Data Roles: 25 Questions From Basic Joins to Window Functions",
  "description": "A preparation guide to SQL interview questions for data analysts, data scientists, analytics engineers and data engineers: 25 questions grouped by difficulty with explanations, common traps, how answers are assessed and how to practise efficiently.",
  "author": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "publisher": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "datePublished": "2028-01-05",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://onlyaijobs.eu/blog/sql-interview-questions-data-roles"},
  "inLanguage": "en",
  "citation": [
    {"@type": "CreativeWork", "name": "PostgreSQL documentation", "url": "https://www.postgresql.org/docs/"},
    {"@type": "CreativeWork", "name": "Modern SQL", "url": "https://modern-sql.com/"},
    {"@type": "CreativeWork", "name": "SQL.org", "url": "https://www.sql.org/"},
    {"@type": "CreativeWork", "name": "dbt documentation", "url": "https://docs.getdbt.com/"},
    {"@type": "CreativeWork", "name": "Apache Spark documentation", "url": "https://spark.apache.org/docs/latest/"},
    {"@type": "CreativeWork", "name": "Stack Overflow Developer Survey 2024", "url": "https://survey.stackoverflow.co/2024/"},
    {"@type": "CreativeWork", "name": "HackerRank", "url": "https://www.hackerrank.com/"},
    {"@type": "CreativeWork", "name": "CBS Open Data (Statistics Netherlands)", "url": "https://www.cbs.nl/en-gb/our-services/open-data"}
  ],
  "mentions": [
    {"@type": "Organization", "name": "OnlyAIJobs"},
    {"@type": "Thing", "name": "SQL"},
    {"@type": "Thing", "name": "Window functions"},
    {"@type": "Thing", "name": "Common table expressions"},
    {"@type": "Thing", "name": "Joins"},
    {"@type": "Thing", "name": "Data analysis"}
  ]
}
</script>

SQL is the most widely tested technical skill in data hiring. Data analysts, data scientists, analytics engineers, data engineers and even many ML engineers face SQL questions, either in online assessments, live coding sessions or take-home tasks. The Stack Overflow Developer Survey 2024 again listed SQL among the most commonly used languages by professional developers, which reflects how central it is to data work. Yet many candidates underestimate SQL interviews, assuming basic SELECT statements are enough, and then struggle with window functions, tricky joins or NULL handling under time pressure.

This guide presents 25 SQL interview questions for data roles, grouped from basic to advanced, with explanations of what each tests and the traps to avoid. It also explains how answers are assessed, how questions differ by role, and how to practise efficiently. Examples use standard SQL that works in PostgreSQL and most modern databases; the PostgreSQL documentation and Modern SQL are excellent references for checking syntax and behaviour.

## How SQL Interviews Work

Common formats include:

- **Online assessments**, often on platforms such as HackerRank, with auto-graded queries.
- **Live coding**, where you write queries in a shared editor while explaining your thinking.
- **Whiteboard or document queries**, without running code.
- **Take-home tasks**, combining SQL with analysis and reporting.
- **Conceptual questions**, such as explaining the difference between join types or indexes.

Interviewers typically use a small schema, such as `users`, `orders`, `products` and `events`. Before writing queries, always clarify the schema: primary keys, whether values can be NULL and what each row represents.

## What Interviewers Assess

| Criterion | What strong looks like |
|---|---|
| Correctness | Query returns the right result, including edge cases |
| Clarity | Readable formatting, meaningful aliases, CTEs for steps |
| Understanding | Can explain why the query works |
| Edge cases | Handles NULLs, duplicates, ties and empty groups |
| Efficiency awareness | Avoids unnecessary scans, understands indexes at a basic level |
| Communication | Clarifies requirements and verifies results |

## Level 1: Fundamentals

**1. Select users who signed up in 2027.** Tests filtering with WHERE and date handling. Trap: time zones and timestamp boundaries; use a range such as `signup_at >= '2027-01-01' AND signup_at < '2028-01-01'` rather than functions that prevent index use.

**2. Count orders per user.** Tests GROUP BY and COUNT. Trap: users with zero orders disappear unless you start from `users` with a LEFT JOIN and count a column from `orders`.

**3. Find the total revenue per product category.** Tests joins and SUM.

**4. List users who have never placed an order.** Tests LEFT JOIN with `WHERE o.order_id IS NULL`, or NOT EXISTS. Trap: NOT IN with a subquery that can return NULL produces no rows.

**5. Return the ten most recent orders.** Tests ORDER BY and LIMIT, or FETCH FIRST in standard SQL.

**6. Explain the difference between WHERE and HAVING.** WHERE filters rows before aggregation; HAVING filters groups after aggregation.

**7. Explain INNER, LEFT, RIGHT and FULL OUTER joins.** Be ready to describe which rows each returns and when to use them.

## Level 2: Intermediate

**8. Find users with more than three orders in the last 30 days.** Tests filtering by date, GROUP BY and HAVING.

**9. Compute the average order value per month.** Tests date truncation, such as `date_trunc('month', order_date)` in PostgreSQL, and aggregation.

**10. Find duplicate email addresses in the users table.** Tests GROUP BY with HAVING COUNT(*) > 1. Follow-up: return all rows with duplicate emails, using a subquery or window function.

**11. Compute the share of orders that used a discount code.** Tests conditional aggregation, such as `AVG(CASE WHEN discount_code IS NOT NULL THEN 1.0 ELSE 0 END)`. Trap: integer division in some databases.

**12. Pivot order counts by status into columns.** Tests conditional aggregation with CASE inside SUM or COUNT.

**13. Find products that were never ordered.** Tests anti-joins.

**14. Explain what a common table expression is and why it helps.** CTEs, written with WITH, break complex queries into readable steps and can be reused within the query.

**15. Explain how NULL behaves in comparisons and aggregates.** NULL compared with anything yields unknown, so `= NULL` never matches; COUNT(column) ignores NULLs while COUNT(*) does not; AVG ignores NULLs.

## Level 3: Window Functions

Window functions are the most common differentiator in SQL interviews for data roles.

**16. Rank products by revenue within each category.** Tests `RANK()` or `DENSE_RANK()` with PARTITION BY category ORDER BY revenue DESC. Follow-up: explain the difference between ROW_NUMBER, RANK and DENSE_RANK when ties occur.

**17. Return the top three products per category.** Tests filtering on a window function result, which requires a subquery or CTE because window functions cannot appear in WHERE.

**18. Compute a running total of revenue by day.** Tests `SUM(revenue) OVER (ORDER BY day)`. Follow-up: explain frame clauses such as ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW.

**19. Compute a seven-day rolling average of daily active users.** Tests frame clauses with ROWS BETWEEN 6 PRECEDING AND CURRENT ROW. Trap: missing days in the data make a row-based frame inaccurate; generate a complete date series first or use a range-based frame where supported.

**20. Find each user's previous order date and the gap in days.** Tests LAG.

**21. Identify users who placed orders on three consecutive days.** Tests LAG or the "gaps and islands" technique, which subtracts a row number from the date to group consecutive sequences.

## Level 4: Analytical Scenarios

**22. Compute monthly retention: the share of users active in month N who are active again in month N+1.** Tests self-joins or window functions over user activity, and careful definition of "active".

**23. Calculate a funnel: users who viewed a product, added to cart and purchased within a session.** Tests conditional aggregation by session and handling of event order.

**24. Compute the median order value per country.** Tests `PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY value)` in PostgreSQL, or alternative approaches in databases without it.

**25. Detect anomalies: days where orders are more than three standard deviations from the trailing 28-day mean.** Tests window aggregates combining AVG and STDDEV over frames.

## Common Traps Summarised

- **NULL handling**: NOT IN with NULLs, comparisons with NULL, COUNT differences.
- **Join explosions**: joining two one-to-many tables multiplies rows and inflates sums. Aggregate before joining or use subqueries.
- **Integer division**: cast to decimal when computing ratios.
- **Ties**: specify how ties should be handled in rankings.
- **Time zones and date boundaries**: be explicit.
- **Missing dates**: rolling metrics need complete date series.
- **Distinct counts**: COUNT(DISTINCT user_id) versus COUNT(user_id).

## How Questions Differ by Role

**Data analysts** face many business-style questions: revenue by segment, retention, funnels and cohort analysis, with emphasis on correctness and interpretation.

**Data scientists** see similar questions plus statistical aggregates, experiment analysis and feature preparation.

**Analytics engineers** are tested on modelling, CTE structure, incremental logic and tools such as dbt, whose documentation describes SQL-based transformation workflows.

**Data engineers** face questions about performance, indexing, partitioning, query plans, slowly changing dimensions and large-scale engines such as Spark SQL.

## Performance Questions

Some interviews include questions such as "This query is slow; how would you improve it?". Discuss:

- reading the query plan with EXPLAIN;
- adding appropriate indexes on filter and join columns;
- avoiding functions on indexed columns in WHERE clauses;
- reducing data early by filtering before joining;
- avoiding SELECT * in production queries;
- partitioning large tables by date.

You do not need deep database internals for analyst roles, but basic awareness signals professionalism.

## Writing Readable SQL

Readable SQL is easier to verify and maintain. Interviewers notice:

- consistent capitalisation of keywords;
- one clause per line for complex queries;
- meaningful aliases rather than single letters for many tables;
- CTEs named after what they contain, such as `monthly_active_users`;
- comments explaining non-obvious logic.

## Practising Efficiently

1. **Set up a local database**, such as PostgreSQL, and load a realistic dataset. Public data, for example from CBS open data for Dutch statistics, offers real-world tables.
2. **Practise daily for two to three weeks**, increasing difficulty gradually.
3. **Write each query twice**: once quickly, once refactored for clarity.
4. **Explain queries aloud** as if to an interviewer.
5. **Review mistakes**, especially NULLs and join duplication.
6. **Use platforms with auto-graded exercises** to practise under time pressure.

## SQL Dialects

Interviews may use PostgreSQL, MySQL, SQL Server, BigQuery, Snowflake or Spark SQL. Core syntax is similar, but date functions, string functions and some window function features differ. Ask which dialect is used, and if unsure, write standard SQL and mention dialect-specific alternatives. Resources such as Modern SQL document which features are supported by which databases.

## Live Coding Routine for SQL

1. Clarify the schema, keys and definitions.
2. Restate the question in your own words.
3. Sketch the steps as CTEs.
4. Write the query step by step, checking intermediate results if you can run code.
5. Check edge cases: NULLs, duplicates, ties, empty groups.
6. Discuss performance and alternatives.

## Two Worked Solutions

**Top three products per category (question 17).** A clear solution uses two CTEs. The first aggregates revenue per product and category by joining order items to products and summing quantity multiplied by price. The second applies `DENSE_RANK() OVER (PARTITION BY category ORDER BY revenue DESC)` to that result. The final SELECT filters rows where the rank is at most three. Before writing it, ask whether ties should produce more than three rows: DENSE_RANK keeps all tied products, while ROW_NUMBER picks exactly three, arbitrarily breaking ties unless you add a tiebreaker column such as product ID. Explaining this choice is often worth as much as the query itself.

```sql
WITH product_revenue AS (
  SELECT p.category, p.product_id, SUM(oi.quantity * oi.unit_price) AS revenue
  FROM order_items oi
  JOIN products p ON p.product_id = oi.product_id
  GROUP BY p.category, p.product_id
),
ranked AS (
  SELECT *, DENSE_RANK() OVER (PARTITION BY category ORDER BY revenue DESC) AS rnk
  FROM product_revenue
)
SELECT category, product_id, revenue
FROM ranked
WHERE rnk <= 3
ORDER BY category, rnk;
```

**Three consecutive order days (question 21).** First reduce orders to one row per user per day with SELECT DISTINCT. Then compute `order_day - ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY order_day)` days. For consecutive days, this difference stays constant, so it identifies an "island". Group by user and island, count days, and keep users with a count of three or more. Interviewers like this technique because it shows understanding of how window functions can encode structure, not only rank values. Mention that deduplicating days first is essential; multiple orders on one day would otherwise break the logic.

## Conceptual Questions About Data Modelling

Beyond writing queries, interviewers may ask conceptual questions, especially for analytics engineering and data engineering roles:

- **What are primary keys and foreign keys?** Primary keys uniquely identify rows; foreign keys reference primary keys in other tables and enforce relationships.
- **What is normalisation?** Organising tables to reduce redundancy and update anomalies, typically up to third normal form in transactional systems.
- **What is a star schema?** An analytical model with fact tables, such as orders, surrounded by dimension tables, such as customers, products and dates. It simplifies analytical queries.
- **What is a slowly changing dimension?** A dimension whose attributes change over time, such as a customer's address. Type 2 handling keeps history with validity dates.
- **When would you denormalise?** In analytical systems, to simplify queries and improve read performance, at the cost of redundancy.
- **What is the grain of a table?** What one row represents. Stating the grain explicitly prevents many errors.

## Take-Home SQL Tasks

Take-home tasks often provide a database dump or CSV files and ask several business questions. Assessors look for correct answers, readable and well-structured SQL, explicit assumptions and a short written summary of findings. Organise your submission with one file per question or a well-commented script, include the results, and write a brief note on data quality issues you found. If you used a specific dialect, state it. Submissions that treat the task like a mini analytics project, with verification and clear communication, stand out.

## Communicating Results

In many data roles, writing the query is only half the job; explaining the result is the other half. After solving an analytical question in an interview, briefly interpret the output: what does the retention figure mean, is it high or low compared with expectations, and what caveats apply? Interviewers for analyst and data scientist roles in particular value candidates who connect SQL output to business decisions. A good habit is to end each answer with one sentence of interpretation and one caveat, for example noting that a retention figure excludes users who signed up in the last month because their second month is not complete yet. This shows you understand that numbers without context can easily be misread by the people who rely on them.

## Questions About Data Quality in SQL

Interviewers increasingly ask how you would check data quality with SQL, because analyses built on flawed data mislead decisions. Be ready to describe queries that:

- count rows per day to detect missing loads or sudden drops;
- check uniqueness of supposed primary keys with GROUP BY and HAVING COUNT(*) > 1;
- find orphaned records, such as orders whose user ID does not exist in the users table;
- measure the share of NULLs per column over time;
- detect impossible values, such as negative quantities or future dates;
- compare totals between source and transformed tables.

Analytics engineers often formalise these checks as automated tests in their transformation tools. Mentioning that you would turn repeated checks into automated tests shows maturity beyond ad-hoc querying.

## A Three-Week SQL Practice Plan

**Week 1: Fundamentals and intermediate.** Practise filtering, joins of every type, aggregation, HAVING, CASE expressions and CTEs. Solve questions 1 to 15 from this guide on your own dataset, then invent variations.

**Week 2: Window functions.** Focus on ranking, running totals, rolling averages, LAG and LEAD, and gaps and islands. Write each solution twice: once correct, once refactored for readability.

**Week 3: Analytical scenarios and mocks.** Practise retention, funnels, cohort tables and anomaly detection. Do at least two timed mock interviews with a friend, explaining queries aloud and handling follow-up questions about NULLs, ties and performance.

## What References and Data Show

**The PostgreSQL documentation**, **Modern SQL** and **SQL.org** explain SQL syntax, functions and standard behaviour.

**The dbt documentation** shows how SQL is used in modern analytics engineering.

**Apache Spark documentation** covers Spark SQL for large-scale data processing.

**The Stack Overflow Developer Survey 2024** confirms SQL's continued importance among professional developers.

**HackerRank** illustrates the online assessment format many employers use.

**CBS open data** provides realistic public datasets for practice.

## Common Mistakes

**Not clarifying the schema.** Wrong assumptions produce wrong answers.

**Ignoring NULLs.** The most common source of subtle errors.

**Join explosions.** Sum after joining many-to-many relationships inflates results.

**Unreadable queries.** Clarity matters for scoring.

**Skipping verification.** Sanity-check counts and totals.

## Key Takeaways

- SQL interview questions span fundamentals, intermediate aggregation, window functions and analytical scenarios.
- Window functions and NULL handling are the most common differentiators.
- Clarify schemas and definitions before writing queries.
- Questions vary by role: analysts focus on business metrics, engineers on performance and modelling.
- Daily practice on a local database with realistic data is the most efficient preparation.

## Where to Start

Install PostgreSQL, load a public dataset and solve five of the questions above today, explaining each query aloud. Then explore data analyst, data scientist and analytics engineering vacancies at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs). Employers can list their first vacancy free via info@onlyaijobs.eu.

## Frequently Asked Questions

### (Scenario: graduate) How much SQL do I need for a junior data analyst role?
Solid joins, aggregation, filtering, CTEs and basic window functions. Advanced performance tuning is rarely expected.

### (Scenario: data scientist) Will I be tested on SQL if the role is ML-focused?
Often yes. Many teams expect data scientists to extract and prepare data with SQL.

### (Scenario: candidate unsure about dialect) What if I do not know the company's SQL dialect?
Write standard SQL and mention dialect-specific alternatives. Ask the interviewer if needed.

### (Scenario: candidate who made a mistake) What if I realise my query is wrong during the interview?
Say so, explain the issue and fix it. Catching your own errors is a positive signal.

### (Scenario: employer) Can we list data roles on OnlyAIJobs?
Yes. Your first vacancy is free via info@onlyaijobs.eu.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "How much SQL do I need for a junior data analyst role?", "acceptedAnswer": {"@type": "Answer", "text": "Solid joins, aggregation, filtering, CTEs and basic window functions."}},
    {"@type": "Question", "name": "Will ML-focused data scientists be tested on SQL?", "acceptedAnswer": {"@type": "Answer", "text": "Often yes; many teams expect data scientists to work with SQL."}},
    {"@type": "Question", "name": "What if I do not know the company's SQL dialect?", "acceptedAnswer": {"@type": "Answer", "text": "Write standard SQL and mention dialect-specific alternatives."}},
    {"@type": "Question", "name": "What if I realise my SQL query is wrong during the interview?", "acceptedAnswer": {"@type": "Answer", "text": "Say so, explain and fix it; catching your own errors is positive."}},
    {"@type": "Question", "name": "Can we list data roles on OnlyAIJobs?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; the first vacancy is free via info@onlyaijobs.eu."}}
  ]
}
</script>
