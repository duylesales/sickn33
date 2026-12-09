An open letter to every founder about to pilot with legal or professional clients

Dear founder,

Their IT team will look. Probably faster than you think.

Nina de Groot, a former policy analyst in Den Haag, built PolicyPilot with Cursor: a document review tool for NGOs and legal consultancies that tracks regulatory changes and flags compliance risks in contracts. It worked well enough to pilot with two small legal consultancies near the city centre.

As part of its own vendor process, one consultancy's IT team ran a basic security check. Here's what it found:
- Several API endpoints had no rate limiting and no request authentication. Anyone who found the right URL pattern could pull data without logging in.
- Client documents were stored without encryption at rest, a serious issue for firms handling confidential legal material.

LaunchStudio added authentication middleware across all API routes, implemented rate limiting and encrypted document storage at rest. It took 7 business days and cost €1,750. Afterwards, the same IT team signed off on PolicyPilot for full deployment.

In Nina's words: "I'd built something that looked ready for legal clients. It took their IT team about ten minutes to find out it wasn't." - Nina de Groot

With respect for your clients' confidentiality,
The LaunchStudio team

P.S. Which of your API endpoints answer without asking who's calling?

https://launchstudio.eu/en/blog/make-a-ai-den-haag

#AINativeFounder #LaunchStudio #Manifera #MakeAnAIProduct #DenHaag
