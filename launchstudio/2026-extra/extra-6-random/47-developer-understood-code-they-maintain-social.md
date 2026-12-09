A letter to the founder onboarding a new developer

Dear founder,

Here is a test worth running during onboarding: ask your new hire to explain one core part of your product. Then listen to how specific the answer is.

Fien Kramer, a founder in Harderwijk, did exactly that. She had grown TicketVolg, a support ticket tool built with Bolt, to the point where a second developer made sense as ticket volume grew. She walked through the ticket routing logic with the new hire, expecting a quick confirmation. Instead, the answers stayed vague: "it prioritizes based on some rules," with no specifics on what the rules were or how conflicts between them were resolved.

So she brought the codebase to LaunchStudio for an independent read. Engineers traced the routing logic and found:
- it handled common cases reasonably well,
- it had no defined behaviour for tickets matching multiple priority rules at once,
- it silently picked whichever rule was checked last in the code, a behaviour nobody, including Bolt's original output, had ever explicitly decided on.

The team documented the actual logic, replaced the ambiguous case with an explicit, intentional priority order, and gave Fien and her new developer a clear written reference. Code comprehension audit and routing logic documentation: 8 business days, €1,300. Now any future developer can be tested against it the same way.

"I asked a simple question expecting a simple answer, and instead I found out nobody actually knew how a core part of my own product worked." - Fien Kramer

Ask the simple question,
The LaunchStudio team

P.S. Which part of your product could you, or your developer, not explain in specifics?

https://launchstudio.eu/en/blog/developer-understood-code-they-maintain

#AINativeFounder #LaunchStudio #Manifera #CodeComprehension #ProductionReady
