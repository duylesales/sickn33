Myths about adding vector search from a tutorial, tested against ClauseBank.

Nadia Ferreira built ClauseBank, a contract-search SaaS for mid-sized law firms, with Bolt. She added semantic search over uploaded contracts using pgvector inside her existing Supabase database, following a tutorial that had it working within a day.

MYTH: If search works in your own testing, it's done.
FACT: She moved on to other features without revisiting it. Eight months and 40 law-firm customers later, an enterprise prospect's IT review asked whether one firm's search could ever return a chunk of another firm's confidential contract. Nadia couldn't answer confidently.

MYTH: If the UI never shows it, it can't happen.
FACT: LaunchStudio found Row Level Security had never been enabled on the embeddings table. Any authenticated user's search could technically retrieve any firm's chunks, even though the UI never surfaced them that way in normal use.

MYTH: Fixing isolation hurts search quality.
FACT: The team enabled and verified RLS scoped to auth.uid() and firm ID on the embeddings table, added a re-ranking step that improved retrieval relevance, and ran adversarial test queries confirming cross-tenant retrieval was now impossible, not just hidden. €1,700 with the Launch & Grow Package, secured and verified in 6 business days.

MYTH: Admitting a vulnerability loses the deal.
FACT: ClauseBank passed the enterprise security review with the issue documented as remediated, and Nadia closed her largest contract to date, a 200-seat enterprise deployment.

Is RLS switched on for your embeddings table, or only for the tables you remember?

https://launchstudio.eu/en/blog/choosing-vector-database-vendor-enterprise

#LaunchStudio #Manifera #AISaaS #VectorDatabase #RAGSecurity
