One console query, 4,000 contracts. David's legal AI assistant, in numbers.

1 solo founder
David, in Amsterdam, built an AI legal assistant on Next.js and Supabase. Lawyers uploaded sensitive contract PDFs, turned into pgvector embeddings for the AI to query.

0 RLS policies
To move fast, he queried Supabase straight from the React frontend, with basic authentication and RLS off, trusting hidden UI URLs.

1 week
After the beta launch, a big spike in OpenAI costs.

4,000+ contracts
Accessed by one user account, belonging to other law firms.

1 line
supabase.from('contracts').select('*'), typed into the browser console, downloading confidential documents from competing firms.

1 decision
Facing a catastrophic GDPR breach, David took the app offline immediately and called LaunchStudio.

4 operations
SELECT, INSERT, UPDATE and DELETE, covered by RLS on every table once LaunchStudio's database engineers stepped in, including the separate pgvector embeddings table the original migration had missed. Policies required auth.uid() to match the contract's tenant_id before anything happened.

2 more fixes
OpenAI calls moved into secure Supabase Edge Functions, and every use of the service_role key audited to confirm none was reachable from the frontend.

5 days
Until David relaunched. €2,800 with the Launch Ready database hardening package.

€3,000 MRR
An enterprise contract, won after passing a strict security audit by a major Dutch law firm.

"I built a great AI tool, but I built a terrible database. LaunchStudio secured my backend and saved my company from a massive lawsuit." - David

What would one console query return from your database?

https://launchstudio.eu/en/blog/supabase-postgresql-row-level-security-ai

#LaunchStudio #Manifera #AISaaS #WhySupabaseRowLevelS #TechFounders
