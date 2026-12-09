An open letter to every founder whose product depends on an AI provider

Dear founder,

Your provider will have a bad afternoon. What will your users see?

Sven Kramer, a former customer support trainer in Alkmaar, built SupportSchrijver with Bolt: an AI tool that drafts suggested customer support responses for small e-commerce businesses. It had solid per-request error handling for brief, isolated failures, but nothing that told a sustained outage apart from an occasional failed request.

Then his AI provider had a roughly two-hour outage. For that entire window, SupportSchrijver's users saw the same generic "something went wrong, please try again" message on every attempt. No hint of what was happening or how long it would last. Several customers understandably assumed SupportSchrijver itself was broken, and contacted Sven directly, confused and frustrated.

LaunchStudio implemented outage-pattern detection and a clear, honest status message for sustained provider issues, separate from the existing per-request error handling. When another outage did happen several months later, users got a single, clear explanation instead of repeated, confusing errors. Sustained outage detection and messaging: 3 business days, €900.

"Two hours of the exact same unhelpful error message, repeated every time anyone tried to use the feature, made it look like my product itself was broken rather than a provider having a bad afternoon. The actual fix wasn't complicated - it just required someone to specifically think about the difference between one failed request and two straight hours of them." - Sven Kramer

Plan for the long outage, not just the single failure,
The LaunchStudio team

P.S. Can your app tell one failed request apart from two hours of them?

https://launchstudio.eu/en/blog/what-happens-ai-model-provider-outage

#Uptime #ErrorHandling #AINativeFounder #LaunchStudio #Manifera
