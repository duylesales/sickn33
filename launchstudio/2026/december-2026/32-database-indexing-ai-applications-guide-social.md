Tom Hermans thought he needed a better AI model. He needed a database index.

Tom, a real estate agent in Helmond, had built MakelaarChat with Cursor: an AI assistant that let agents quickly search years of client conversation history and property notes. With his own small dataset, it felt instant. Six months after launching to 40 fellow agents, some with thousands of client interactions, searches were taking 6-8 seconds. Agents started saying it felt "broken."

Tom had already ruled out his AI provider. The AI portion's response times were normal. He suspected the database, and told LaunchStudio exactly that.

The investigation confirmed it. MakelaarChat's conversation-search queries had no composite index on agent ID and timestamp together. So every search scanned the agent's entire conversation history sequentially, instead of jumping straight to the relevant, recent records. A semantic-search feature Tom had added later was similarly unindexed.

LaunchStudio added the missing composite indexes, a specialised vector index for the semantic search, and slow-query monitoring to catch future indexing gaps as MakelaarChat keeps growing. €1,400 for a database performance audit and indexing, resolved in 3 business days.

Search times went from 6-8 seconds back to under 200 milliseconds immediately after the index changes, with zero changes to the frontend or user experience. His most active agents, the ones closest to leaving out of frustration, stayed.

"I thought I needed a better AI model or more expensive hosting. It turned out to be a missing index - a tiny database change that took less than a day and fixed a problem I'd been quietly living with for two months." - Tom Hermans, MakelaarChat

Did your app get slower as your customers' data grew?

https://launchstudio.eu/en/blog/database-indexing-ai-applications-guide

#DatabasePerformance #LaunchStudio #Manifera #AINativeFounder #SaaS #PostgreSQL
