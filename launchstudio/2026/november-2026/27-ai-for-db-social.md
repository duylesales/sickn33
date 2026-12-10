A letter to the founder whose vector search just met real data

Dear founder,

A search that's instant on 1,500 documents can fall over at 4 million chunks. It's the architecture that has to scale, not the prompt.

Simon Dubois, a legal-tech founder in Brussels, built ContractContext in Lovable: law firms upload past contracts and search them semantically for precedent clauses. A mid-sized firm's beta with 1,500 contracts was instantaneous.

What happened at enterprise scale:
- a large client uploaded 250,000 contracts, roughly 4 million vector chunks,
- every query hung for 14 seconds, then returned a 504 timeout,
- Supabase CPU hit 100% and stayed there,
- Cursor suggested basic B-tree indexes, useless for high-dimensional vector search.

What LaunchStudio found in a 30-minute triage session: the code was running exact nearest-neighbour sequential scans across 4 million 1536-dimension vectors.

What was rebuilt in 8 business days:
- custom PostgreSQL migrations adding HNSW indexing tuned for text-embedding-3-small dimensions,
- strict connection pooling for the concurrent load from the firm's 400 lawyers,
- Row Level Security on the vector tables for strict multi-tenancy.

€4,800 with the Launch & Grow Package plus Database Scale Add-on.

Semantic search across 4 million rows now returns in 42 milliseconds. Simon kept the enterprise contract, now worth €9,500 MRR.

"Cursor built the UI, but it couldn't comprehend the physics of a database at scale. LaunchStudio didn't just fix my code; they performed open-heart surgery on my database architecture while the patient was alive. They saved the company." - Simon Dubois

Index before you scale,
The LaunchStudio team

P.S. Have you tested your search at the size of your biggest prospect's archive?

https://launchstudio.eu/en/blog/ai-for-db

#AIforDB #VectorDatabases #PostgreSQL #TechStartups #SoftwareEngineering #LaunchStudio
