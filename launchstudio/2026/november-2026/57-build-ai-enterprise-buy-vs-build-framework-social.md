A letter to the engineering leader told to build AI entirely in-house

Dear VP of Engineering,

Building everything yourself sounds like control. Eight months and €400,000 later, it can look very different.

Lars Knudsen is VP of Engineering at CompliFi, a financial compliance firm in Copenhagen. His board mandated an "AI Compliance Officer" to audit millions of transaction records against EU regulations automatically. Lars chose to build it all in-house, with five of his best full-stack engineers.

What eight months produced:
- a struggle with semantic chunking for huge regulation PDFs,
- a standalone vector database that wouldn't sync properly with the main Postgres cluster,
- logic hardcoded to OpenAI, occasionally hallucinating compliance violations and so useless in practice,
- €400,000 in salaries with nothing to show for it.

What LaunchStudio did in a 30-day Architecture Rescue Sprint:
- discarded the standalone vector database and moved the embeddings into Supabase pgvector, fixing the sync problem,
- replaced the naive OpenAI calls with an enterprise RAG pipeline using cross-encoder re-ranking, so the AI pulls only the most relevant regulation text,
- installed an LLM gateway to route tasks dynamically.

€25,000 with the Launch & Grow Package plus Architecture Rescue & RAG Optimization Add-on.

The AI Compliance Officer reached production in exactly 30 days. With the AI infrastructure handled, Lars's engineers could focus on what they knew best: the financial business logic and the frontend. The project succeeded, and Lars kept his job.

"We had arrogant engineers who thought that because they could build a React app, they could build an enterprise AI pipeline. We wasted 8 months trying to invent the wheel. LaunchStudio came in, installed the enterprise-grade AI engine into our VPC, and let our team focus on building the car around it. It was the best strategic decision we made." - Lars Knudsen

Build the car, buy the engine,
The LaunchStudio team

P.S. Which part of your AI project is your team reinventing right now?

https://launchstudio.eu/en/blog/build-ai-enterprise-buy-vs-build-framework

#BuildAI #EnterpriseAI #CTO #AIEngineering #DataSovereignty #LaunchStudio
