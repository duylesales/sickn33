GrensHandel, in numbers.

One standalone tool
Niels Grunwald, with a limited technical background, built GrensHandel with Lovable: a cross-border ordering platform connecting Dutch retailers around Coevorden with German suppliers near Emlichheim. On its own, it worked well.

One integration attempt
It fell apart the moment Niels tried to connect it to a German supplier's existing order-management system.

Three API problems
Field names inconsistent between endpoints. Authentication that only worked through a browser session, not a token a partner system could use. And error responses returning raw database messages that gave away internal table names.

Six weeks
How long the integration had stalled. Niels assumed the German side just had an old system.

7 business days, €1,700
LaunchStudio restructured the API layer with consistent, documented endpoints, added API-key authentication the German partner's system could call directly, and replaced raw error output with clean, predictable responses.

Days
Until the stalled integration was working after the fix.

Two German supplier systems
Now integrated directly with GrensHandel's ordering API, automating orders that used to need manual email confirmation.

"I didn't even know my API was the problem. I thought the German side just had an old system. Turned out my side was never actually built to be called by anything except my own app." - Niels Grunwald

Could another company's system call your API today?

https://launchstudio.eu/en/blog/api-and-ai-coevorden

#AINativeFounder #LaunchStudio #Manifera #APIandAI #Coevorden
