Milo Post paid for "AI-powered security". He got a very well-marketed linter.

Milo, a founder in Purmerend, built VeiligPunt with Bolt: a safety incident reporting tool. Because it handled sensitive incident reports, he went looking for a vendor that marketed AI-powered security, reasoning that a tool built around AI-driven analysis would catch more than he could alone. The landing page was confident: automated vulnerability detection, intelligent code review, continuous security monitoring.

Then he integrated it and looked closely at what it flagged.

Unused variables. Inconsistent naming. A handful of style violations. The output of a fairly standard code linter, with no sign it reasoned about authentication flows, data exposure or authorisation logic. The "AI" seemed limited to an LLM-written summary sentence on top of conventional lint output. Nothing it flagged mattered for a tool holding incident reports tied to real people.

So Milo brought VeiligPunt to LaunchStudio for a real production-readiness review. Engineers found two gaps the "AI-powered" tool never flagged, because a linter isn't built to see them:
- no rate limiting on the incident report submission endpoint,
- report attachments stored at predictable, guessable URLs.

Security review, rate limiting fix and attachment access control: 6 business days, €950. Both gaps were closed before VeiligPunt's public launch, and Milo replaced the linter with a genuine review process.

"I paid for 'AI-powered security' and got a very well-marketed linter. What I actually needed was someone who could read what my app does and tell me where it breaks." - Milo Post

What does your "AI-powered" security tool actually check?

https://launchstudio.eu/en/blog/skeptics-guide-ai-powered-marketing-claims

#AINativeFounder #LaunchStudio #Manifera #AISecurity #DevTools
