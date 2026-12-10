From a $18,000 fine-tuning experiment to cited answers. ClauseIQ, step by step.

STEP 1: The product
Priya Ramaswamy, founder of a legal-tech startup, used Bolt to build ClauseIQ, an AI copilot helping small law firms draft and review contract clauses.

STEP 2: The "serious" path
She was convinced fine-tuning was the proper engineering route. Six weeks and roughly $18,000 in compute went into fine-tuning an open-weight model on 300 sample clauses.

STEP 3: The problems
- Fluent answers, but no way to cite which precedent or template a clause came from. A dealbreaker for firms needing an audit trail.
- Every template library update left the model's knowledge silently out of date.

STEP 4: The re-architecture
LaunchStudio rebuilt the knowledge layer without touching her Bolt-built UI:
- documents embedded and stored in a Postgres/pgvector instance properly scoped with Row Level Security,
- a re-ranking step surfacing the most relevant clause template,
- inline source citations returned with every generated answer.
€3,200 with the Launch & Grow Package, production-ready in 10 business days.

STEP 5: The result
- ClauseIQ cites the exact source template for 100% of generated clauses.
- Average response cost per query is down 61% compared with the fine-tuned model.
- Firms update the template library with no retraining cycle.

When your knowledge changes, does your AI know straight away, or after retraining?

https://launchstudio.eu/en/blog/rag-vs-fine-tuning-cto-decision-framework

#LaunchStudio #Manifera #AISaaS #RAGvsFineTuning #LegalTech
