JurisAI before and after its prototype met a 150-page contract.

Sophie Jenkins, CTO of JurisAI, a LegalTech startup in London, built a prototype that let lawyers upload a contract and get an instant summary of risky clauses. The board loved it. It had been tested on a 3-page NDA. In a beta with a mid-sized law firm, a lawyer uploaded a 150-page merger agreement. The model silently dropped the middle 100 pages, then confidently reported "no risky clauses", missing a major liability clause on page 75. The firm nearly approved a disastrous contract, and cancelled the beta.

BEFORE ➜ AFTER

Whole documents pushed into the prompt ➜ A rewritten ingestion pipeline with semantic chunking
Text beyond the context window silently dropped ➜ The 150-page contract split into 1,000 vector embeddings in Supabase pgvector
The model reading everything at once ➜ A fast vector search feeding the model only the three most relevant paragraphs per question
A confident "no risky clauses" ➜ 500-page documents analysed accurately, because the model only reads targeted chunks
A cancelled beta ➜ The firm re-engaged and a €250,000 enterprise contract secured

LaunchStudio ran a 21-day Production Hardening Sprint. €18,000 with the Launch & Grow Package plus RAG Hardening & Evaluation Pipeline Add-on.

"We were victims of the 'Weekend AI Prototype' illusion. We thought we had built a product, but we had only built a toy. LaunchStudio understood that building an AI product is 10% AI and 90% data engineering. They built the massive, invisible data infrastructure we needed to actually make the AI reliable in the real world." - Sophie Jenkins

What does your AI do with the pages it can't fit?

https://launchstudio.eu/en/blog/ai-prototype-hardening-proof-of-concept

#AIPrototype #AIEngineering #CTO #ProductionAI #RAG #DataEngineering #LaunchStudio
