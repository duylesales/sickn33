CASE FILE: Three months of demo data vs two years of real orders

SUBJECT: MetricRail, a marketing-analytics dashboard for small e-commerce brands, built with Cursor and heavy AI-assisted query generation by Bram Kuiper, a data analyst turned solo founder in Eindhoven.

CONTEXT: The demo ran against a seeded dataset: three months of data and one test store. Fast and polished enough to sign four paying pilot customers in one week.

INCIDENT: Two weeks after signing his largest pilot, a store with two years of order history, the "Revenue by Channel" view started timing out intermittently. Bram assumed it was hosting.

EVIDENCE (LaunchStudio review):
- An N+1 pattern generating one query per marketing channel per week of history: over 400 individual queries for a single page load.
- A missing composite index on the orders table, so every filtered query fell back to a full table scan.
- An unstaggered nightly report job that would query every pilot customer's full history at once at 5:00 AM, as soon as a fifth and sixth customer joined.

REMEDY (Launch Ready package, query optimisation, indexing and export job hardening, live in 9 business days, €2,650):
- Queries rewritten as a single aggregated GROUP BY call.
- The missing index added.
- The export job hardened before it could become a problem.

VERDICT: The view went from a 40-second timeout to under 300 milliseconds, against the same real dataset.

STATEMENT: "My demo data had three months in it. My first real customer had two years. I genuinely didn't know those were different engineering problems until someone showed me the query count." - Bram Kuiper

How many queries does your heaviest page run against a real customer's data?

https://launchstudio.eu/en/blog/dashboards-and-analytics-products-when-it-loads-isnt-enough

#IndieHacker #SaaS #LaunchStudio #Manifera #DataEngineering #AICoding
