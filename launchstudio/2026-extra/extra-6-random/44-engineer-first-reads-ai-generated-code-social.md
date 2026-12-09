CASE FILE: Six files, one pattern, no malice involved

SUBJECT: MonteurApp, a field technician app built steadily over several months by Kevin de Ruiter, a founder in Doetinchem.

BACKGROUND: Kevin added integrations as technicians requested them: a mapping service for job locations, push notifications for schedule changes, a parts lookup tied to a supplier's API. Each worked the moment he asked for it.

EVIDENCE:
- Each new integration embedded its API key directly in the source file handling it.
- Kevin didn't know it was happening.
- The first engineering pass at LaunchStudio, ahead of a wider rollout to more field crews, surfaced all six instances in the same review.
- What he thought was one thing to fix eventually was a pattern running through the whole app.

REMEDY (credential audit, secrets management setup and key rotation, 5 business days, €750):
- Every credential extracted into a proper secrets management setup.
- Each exposed key rotated, since a key that has sat in a repository has to be treated as potentially compromised.
- An automatic check added to catch the pattern going forward.

VERDICT: MonteurApp now manages all integration credentials through a single, properly secured configuration, and the same shortcut can't quietly reappear the next time Kevin asks for a new integration.

STATEMENT: "I had no idea it was happening six times. I thought it was one thing I'd fix eventually, not a pattern running through the whole app." - Kevin de Ruiter

How many API keys are sitting in your source files right now?

https://launchstudio.eu/en/blog/engineer-first-reads-ai-generated-code

#AINativeFounder #LaunchStudio #Manifera #CodeReview #AICodeSecurity
