Deskline before and after a support ticket leaked its system prompt.

Felix Amorim built Deskline, an AI customer-support copilot, with Lovable. Three days into a paid enterprise pilot with a mid-market insurer, the client's security team submitted a support ticket containing a prompt injection attack. The copilot complied. It disclosed its full system prompt and a list of internal knowledge base document titles, some naming other clients. The pilot was halted.

BEFORE ➜ AFTER

System instructions and user content mixed together ➜ Separated with role-based message formatting
Retrieved content returned unfiltered ➜ An output-filtering layer blocking system-prompt and cross-tenant disclosure
One knowledge base for everyone ➜ Per-client scoping at query level
Injected instructions processed like any ticket ➜ A pre-call screening step flagging suspected injection attempts for human review
A halted pilot ➜ The original attack and four new adversarial variants all blocked on re-test

Felix brought in LaunchStudio's Enterprise Hardening package for a focused sprint under his existing frontend. €6,100, pilot-ready in 15 business days.

The insurer resumed the pilot, crediting the depth of the remediation as the reason it didn't close the evaluation out as a failure.

What would your AI support agent reveal if a ticket told it to?

https://launchstudio.eu/en/blog/prompt-injection-hardening-enterprise-pilot-case-study

#LaunchStudio #Manifera #AISaaS #PromptInjection #AISecurity
