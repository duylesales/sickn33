CASE FILE: "The model is too stupid to understand contracts"

SUBJECT: Julia Evans, Lead Product Manager at LexiCore, a LegalTech startup in London. Designed "Contract Summary": upload a 100-page commercial lease, get a 5-bullet summary of liabilities.

ORIGINAL REQUIREMENT: "Send the PDF to OpenAI and ask for a summary." The junior team built exactly that.

TEST RESULTS:
- Sometimes brilliant summaries, sometimes hallucinated clauses that didn't exist.
- €0.45 per API call.
- Timeouts 30% of the time.

JULIA'S REPORT TO THE CEO: "The model is too stupid to understand contracts."

DIAGNOSIS (LaunchStudio technical audit): The AI had been treated like magic. Sending 100 pages forced the model to spread its attention too thin, causing both the hallucinations and the timeouts.

REMEDY (10 business days, €6,200, Launch & Grow Package with RAG Implementation Add-on):
- The lease mapped with vector embeddings instead of sent whole.
- A vector search for paragraphs related to liability, risk and indemnification.
- Only the top 5 paragraphs, about 2 pages, sent for summarisation.

OUTCOME:
- Hallucinations stopped.
- Cost per summary fell from €0.45 to €0.01.
- No more timeouts.
- The feature became the most popular tool on the platform. The model wasn't stupid; the architecture was.

STATEMENT: "I used to think my job as a PM was just writing a good prompt and letting the engineers figure it out. LaunchStudio taught me that designing an AI product requires designing the data flow. They showed me how to use vectors and attention to build a feature that is actually reliable and profitable." - Julia Evans

How much of each document does your AI actually need to read?

https://launchstudio.eu/en/blog/ai-works-transformers-vector-embeddings

#ProductManagement #GenerativeAI #AIEngineering #Transformers #VectorEmbeddings #SaaSArchitecture #LaunchStudio
