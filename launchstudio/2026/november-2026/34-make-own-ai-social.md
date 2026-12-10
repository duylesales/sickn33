CASE FILE: €42,000 spent teaching an AI to be a lawyer

SUBJECT: David Weber, a former corporate lawyer in Frankfurt. Wanted ContractForge, an AI assistant drafting complex M&A contracts under German corporate law.

DECISION: Convinced general models weren't specialised enough, he hired two freelance machine learning engineers. They rented AWS GPU clusters and spent €42,000 over three months fine-tuning an open-source Llama model on thousands of past M&A contracts.

FINDINGS:
- The model sounded highly professional, but its clauses were often legally nonsensical.
- When German tax law changed mid-development, the engineers said fine-tuning would have to start over.
- Half his pre-seed funding was gone, and the product was a legal liability.

REMEDY: David halted development and called LaunchStudio, which advised abandoning the fine-tuned model completely. In 12 business days:
- his M&A contract database vectorised into a highly secure, multi-tenant Supabase instance,
- connected to a standard, unmodified GPT-4o endpoint,
- a hybrid search finding the three most relevant clauses from past successful contracts and passing them to GPT-4o as context.
€5,800 with the Launch & Grow Package plus Advanced RAG Add-on.

OUTCOME:
- Contracts drafted reliably, citing the past contracts used.
- When the law changes, David updates the text files and the AI is current instantly.
- Infrastructure costs down from thousands in GPU rentals to €150 a month.
- First three law firm clients a month later, €5,500 MRR.

STATEMENT: "I wasted €40,000 trying to teach an AI to be a lawyer. LaunchStudio taught me that you don't need to teach the AI anything; you just need to hand it the right documents at the right time. They replaced a massive, expensive ML project with an elegant, cheap data pipeline." - David Weber

Does your AI need training, or just the right documents?

https://launchstudio.eu/en/blog/make-own-ai

#AITools #TechStartups #SoftwareEngineering #B2BSaaS #RAG #MachineLearning #LaunchStudio
