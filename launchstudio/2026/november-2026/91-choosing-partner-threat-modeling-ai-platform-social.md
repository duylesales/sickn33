The questionnaire item no answer could get past (dramatized, real facts)

LAW FIRM QUESTIONNAIRE: Please provide a documented threat model covering data handling, model input and output boundaries, and third-party API exposure.
TOBIAS: I'll answer it item by item.
TOBIAS (later): I can't even describe my trust boundaries.

Tobias Reinholt had built ClauseCheck, an AI contract-review tool, with Bolt. A mid-sized law firm was ready to pilot it, as long as that one questionnaire item got a real answer.

He brought in LaunchStudio's Enterprise Hardening package for a fixed-scope threat-modeling engagement.

LAUNCHSTUDIO: First finding. Uploaded contract text goes straight to the LLM, unsanitised.
TOBIAS: Meaning?
LAUNCHSTUDIO: A crafted contract document could carry a prompt injection.
TOBIAS: And the second?
LAUNCHSTUDIO: Your OpenAI API key has no rate limiting. That's a runaway-cost risk.
TOBIAS: Fix both?
LAUNCHSTUDIO: An input-sanitisation layer in front of the LLM, and the API moved behind a rate-limited server-side proxy. Then a threat model document that describes controls you actually have.

€3,200, production-ready in 9 business days.

Tobias submitted the threat model along with the remediated controls. The law firm approved the pilot with no follow-up questions.

The difference was not a better-written answer. It was a system where the answer was already true, so the document only had to describe it.

If a buyer asked you to draw your trust boundaries today, could you?

https://launchstudio.eu/en/blog/choosing-partner-threat-modeling-ai-platform

#LaunchStudio #Manifera #AISaaS #ThreatModeling #AppSec
