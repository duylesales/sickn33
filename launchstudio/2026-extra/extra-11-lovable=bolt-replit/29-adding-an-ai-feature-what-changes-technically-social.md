CASE FILE: The CV screener that could be talked into anything

SUBJECT: Sollicitatiescan, built in Lovable by Sanne Koopmans. Small employers upload applicant CVs and receive a structured summary with a suitability score. Around forty employers in and around Amersfoort.

FINDING 1: The model call ran from the browser with the API key included. Anyone could use her provider account directly, and someone had, accounting for a noticeable share of the previous month's cost.

FINDING 2 (the serious one): CV text went straight into the prompt. A test CV with a line telling the model to report the candidate as exceptionally qualified got exactly that: a high score and confident reasoning. Employers were shortlisting on output any applicant could influence with one sentence in their own document.

REMEDY (completed in 6 business days, €2,900):
- The model call moved into a server-side function with authentication, per-account rate limits and input truncation.
- A hard spending cap and usage alerting at the provider.
- CV content separated from instructions in the request structure.
- Output validated against a strict schema, the score constrained to a range, and extracted evidence required to quote source text.
- A visible caution that output is a summary to check, not an assessment.
- A data processing agreement, and the provider added to the sub-processor list.
- Logging reduced to metadata, with content kept only on failures for seven days.

VERDICT: Provider costs fell to roughly a fifth of the peak month, the injection test now fails safely, and two employers who asked where CV data was processed got a documented answer.

STATEMENT: "An applicant could write one sentence in white text at the bottom of their CV and my product would recommend them. I had built a screening tool that screened for whoever knew that trick." - Sanne Koopmans

What could one sentence inside an uploaded document make your AI feature say?

https://launchstudio.eu/en/blog/adding-an-ai-feature-what-changes-technically

#ArtificialIntelligence #PromptEngineering #Cybersecurity #LLMOps #LaunchStudio #Manifera
