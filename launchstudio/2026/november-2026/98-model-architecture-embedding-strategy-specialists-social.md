A letter to the founder who keeps swapping embedding models

Dear founder,

When search results are "close but not quite," the model is the obvious suspect. It isn't always the guilty one.

Marisol Cabrera built KnowledgeDock, an internal documentation-search tool, in Cursor, on a RAG pipeline. For six months, users complained that results were close but not quite right. Embedding costs were growing three times faster than her user base. She swapped embedding models twice. Neither swap helped.

So LaunchStudio ran a fixed-scope benchmark: precision and recall measured against her real documentation and real query logs. The data pointed somewhere else entirely. Her chunking strategy was splitting technical documents mid-procedure, so the retrieved chunks were missing the context that made them useful.

The fix:
- chunk size and overlap retuned to respect the structure of her documents,
- a lightweight reranking step added.

€2,900 with the Launch & Grow Package, production-ready in 8 business days.

Retrieval precision rose 41%. Within a month, "not quite right" support tickets dropped to near zero, and embedding costs came back in line with user growth.

Measure before you swap,
The LaunchStudio team

P.S. Have you ever measured your retrieval precision on your own documents and real queries, or only on a demo set?

https://launchstudio.eu/en/blog/model-architecture-embedding-strategy-specialists

#LaunchStudio #Manifera #AISaaS #RAGArchitecture #TechFounders
