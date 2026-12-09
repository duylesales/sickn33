Dear founder who picked the most famous model for every task,

You're in good company. Hugo Verheij did the same with Intakehulp, a tool built with Lovable and Supabase that helps small law firms process new client inquiries: extract key facts, classify the area of law and draft a first reply in Dutch. Every step used one large model through a US API endpoint, called from four different edge functions with slightly different code.

It worked, but:
- costs were high relative to the subscription price,
- responses sometimes took over twenty seconds,
- a law firm's privacy officer asked where inquiries were processed, whether they were retained and whether a processing agreement covered them, and Hugo couldn't answer precisely,
- and when the provider announced the retirement of his model version, he had no way to check whether a newer one would behave the same.

Here's what LaunchStudio did in 12 business days, for €4,800. First, an evaluation set of 120 anonymised inquiries with expected classifications, extracted facts and approved reply drafts. Testing showed a smaller, cheaper model matched the large one on classification and fact extraction, while drafting benefited from a larger model. All calls moved behind one provider abstraction with configuration per task, schema-validated structured outputs, timeouts, retries and cost logging. Processing moved to EU regions through a cloud platform, under agreements with no training use and limited retention, with a fallback model for drafting outages.

What changed: AI costs per inquiry fell by about 70%. Average processing time dropped from around 18 seconds to 5. The privacy officer approved the integration based on a one-page processing statement. And when the model version was retired, Hugo switched by changing configuration and rerunning the evaluation set in an afternoon.

"I had chosen the most famous model for everything. Testing showed that the right model depended on the task, and that the real asset was being able to switch." - Hugo Verheij

Yours in model-agnostic engineering,
The LaunchStudio team

P.S. If your provider retired your model tomorrow, how would you know the replacement works?

https://launchstudio.eu/en/blog/choosing-an-llm-api-for-an-eu-saas-openai-anthropic-or-mistral

#LLM #AIEngineering #GDPR #LegalTech #AIFounder #LaunchStudio #Manifera
