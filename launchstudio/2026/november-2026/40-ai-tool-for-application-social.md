Myths about modernising a legacy monolith, tested against MedTech Solutions.

Thomas Gruber is VP of Engineering at MedTech Solutions, a healthcare SaaS company in Vienna. Its patient management system was a two-million-line PHP monolith from 2012. Shipping a feature took three weeks, because changing scheduling often broke prescriptions.

MYTH: Modernisation means a full rewrite.
FACT: The board refused a two-year feature freeze. LaunchStudio proposed an AI-accelerated Strangler Fig approach instead, starting with the most painful bottleneck: the scheduling module.

MYTH: AI can just translate the old code file by file.
FACT: Thomas tried that with ChatGPT, and the new code kept breaking on hidden database dependencies. LaunchStudio first vectorised the whole monolith into a secure Supabase pgvector instance and mapped exactly where scheduling logic touched the rest of the system.

MYTH: You can't verify a migration without risk.
FACT: An API gateway went in front of the application. Claude 3.5 Sonnet translated the scheduling logic into a standalone Node.js microservice, generating 500 unit tests alongside it. The new service then ran in Shadow Mode for two weeks, receiving real appointment requests in parallel with the PHP monolith, outputs compared. At a 100% match, they flipped the switch.

MYTH: It takes a year.
FACT: The extraction took 4 months instead of the projected 12, saving €120,000 in engineering costs with zero downtime. €35,000 for Phase 1 of the Enterprise Modernization Package. Scheduling updates now deploy in 20 minutes without risking prescriptions.

"Trying to rewrite a monolith is like trying to change the tires on a car while driving 120km/h on the Autobahn. LaunchStudio used AI not just to write code, but to map the madness of our 10-year-old system. The Strangler Fig pattern they implemented gave our board the confidence to modernize without fear." - Thomas Gruber, VP of Engineering, MedTech Solutions

Which module of your legacy system would you strangle first?

https://launchstudio.eu/en/blog/ai-tool-for-application

#EnterpriseArchitecture #ApplicationModernization #LegacyCode #Microservices #AIEngineering #StranglerFig #LaunchStudio
