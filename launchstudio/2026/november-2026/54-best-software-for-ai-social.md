CASE FILE: A confidential clause shown to a junior associate

SUBJECT: Martin Becker, CTO of LexAI, a LegalTech startup in Frankfurt. Built an AI contract analyser fast, with Pinecone for vectors and a large LangChain pipeline for logic.

REQUIREMENT (first enterprise law firm): Strict user-level access. A junior paralegal must never search the embeddings of a senior partner's confidential M&A contracts.

PROBLEM:
- Pinecone was a standalone database, so the existing PostgreSQL authorisation logic couldn't filter vectors.
- The team wrote complex manual filters in Node.js before every Pinecone query.
- Slow and error-prone. A minor bug let the AI leak a confidential clause to a junior associate.
- The law firm threatened to cancel.

REMEDY (LaunchStudio, 14-day Stack Migration Sprint, €15,500, Launch & Grow Package with Architecture Migration Add-on):
- Pinecone removed, and 500,000 vector embeddings migrated into Supabase pgvector.
- Vectors linked directly to the User and Role tables in PostgreSQL.
- Row Level Security enforced at the database level.

OUTCOME:
- The manual Node.js filtering code deleted entirely.
- The database itself rejects any vectors a junior paralegal shouldn't see.
- Query latency down 30%, with no network hop between two databases.
- The law firm signed a multi-year enterprise agreement.

STATEMENT: "We chose our AI stack based on what was popular on Twitter, not based on enterprise architecture requirements. LaunchStudio showed us that the 'easiest' tool is rarely the 'best' tool for production. Migrating to pgvector saved our biggest contract because it gave us the mathematical security our clients demanded." - Martin Becker

Can your database enforce who sees which vectors, or does your code have to remember?

https://launchstudio.eu/en/blog/best-software-for-ai

#BestSoftwareForAI #TechStack #AIEngineering #CTO #pgvector #LlamaIndex #LangChain #LaunchStudio
