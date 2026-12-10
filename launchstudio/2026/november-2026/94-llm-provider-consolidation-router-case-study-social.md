For eleven days, DocuSense's summarisation feature was broken, and nobody on the team knew.

Priya Nair had built DocuSense, a contract-analysis SaaS, with Lovable, on three AI providers. OpenAI handled document summarisation. Anthropic's API had been added as a fallback after an OpenAI outage six months earlier. Gemini ran the high-volume clause extraction, chosen for cost. Each integration had its own error handling, and nothing tied them together.

Then Anthropic changed a response format. The fallback path broke silently. Summarisation requests failed, and there was no unified logging to show it. The failure surfaced only when a customer complained, eleven days later.

Priya brought in LaunchStudio's Launch & Grow package for a focused sprint under her existing frontend:
- a unified AI router with provider adapters and normalised error handling,
- an incremental migration of every existing integration, with side-by-side verification,
- a cost and latency dashboard broken down per provider.

€3,600, production-ready in 10 business days.

Health checks now make that kind of silent failure structurally impossible. And the new dashboard surfaced something nobody had been looking for: 30% of clause-extraction calls were going to a more expensive model than the task needed. Redirecting them cut monthly AI spend by 22%, with no change in output quality.

One problem fixed, one discovered, both because the system could finally be seen as one system.

If one of your AI providers failed tonight, how many days until you'd know?

https://launchstudio.eu/en/blog/llm-provider-consolidation-router-case-study

#LaunchStudio #Manifera #AISaaS #LLMRouter #TechFounders
