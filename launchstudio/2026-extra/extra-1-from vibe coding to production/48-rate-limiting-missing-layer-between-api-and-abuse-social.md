Does your app call a paid AI API? Tick what's true:

☐ Users can send text to an endpoint that triggers a real, metered AI call
☐ You only ever tested it at your own modest volume
☐ Nothing limits how many requests one account can send
☐ Your login endpoint has no request limit either
☐ You'd only notice abuse when the provider bill arrives

How many did you tick? Casper Mulder could have ticked all five.

Casper, a former copywriter in Zutphen, built TekstVeredelaar with Bolt: an AI tool that refines marketing copy submitted by small business owners. Roughly two months after launch, his AI provider bill came in far beyond what his known customer count should produce.

The cause: a single user account had sent several thousand requests to the text-refinement endpoint over a short period. A buggy browser extension, an automated script or deliberate misuse? It was never definitively established. Every request triggered a real, metered call to his AI provider, and nothing stopped it.

What LaunchStudio put in place, in 3 business days for €950:
✔ Per-user rate limiting on the text-refinement endpoint
✔ Tighter limits on the login flow, closing a separate credential-stuffing risk
✔ Protection against a repeat of the unexpected cost spike

"I never once thought about how many times someone could hit that endpoint, because during my own testing I obviously never tried thousands of requests in a row. One account, doing exactly that for reasons I never fully figured out, cost me more in a few hours than I'd normally spend on AI costs in a month." - Casper Mulder

How many requests could one account send to your AI endpoint right now?

https://launchstudio.eu/en/blog/rate-limiting-missing-layer-between-api-and-abuse

#IndieHacker #LaunchStudio #Manifera #VibeCoding #AISecure
