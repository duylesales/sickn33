Dorin Ionescu had already asked for an Algolia quote. He assumed that's simply what good search costs.

Dorin was building Clarifox in Bolt, an internal knowledge-base tool for small customer support teams. He projected around 8,000 articles within the first year, and the search box felt sluggish in testing.

So he started pricing a search service.

A quick check told a different story. The table held only 400 seed articles. Size wasn't the problem. The search used an unindexed ILIKE query, and each result loaded its tags separately in an N+1 pattern.

EXPLAIN ANALYZE showed the query taking 340ms, almost entirely index-free scanning. That would only get worse as content grew. But it wasn't evidence that Postgres couldn't handle the job.

The fix replaced ILIKE with a tsvector column, a GIN index and ts_rank relevance ordering across title and body, with the title weighted higher. The N+1 tag loading was fixed in the same pass.

In load testing at the target 8,000-article volume, search responded in under 15ms, with proper relevance ranking that Algolia would have needed separate configuration to match.

Clarifox shipped without a second infrastructure bill. Search now returns typo-tolerant-enough, relevance-ranked results using nothing but the Postgres database it already runs. Launch Ready engagement, search and query performance review: delivered in 3 business days.

"I was ready to pay a monthly search bill because I assumed that's just what search costs. Turns out my search problem was an indexing problem, not a 'need a different database' problem." - Dorin Ionescu

Have you run EXPLAIN ANALYZE on your slowest query before buying new infrastructure?

https://launchstudio.eu/en/blog/search-when-a-database-query-stops-being-enough

#IndieHacker #Postgres #ProductionReady #SaaS #LaunchStudio #Manifera
