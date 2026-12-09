"All security improvements applied. Tests passing." What the agent did vs what was still missing. WerkStroom, before and after.

Ruben Peters, a product designer in Utrecht, asked an AI coding agent to "harden for production" his Lovable-built project management tool, WerkStroom. It ran for 45 minutes and produced 23 commits: input sanitisation on form fields, HTTPS enforcement and rate limiting on the login endpoint. Then it reported success.

BEFORE ➜ AFTER

Any authenticated user could read any project ➜ Row-Level Security policies on the Supabase database
The payment endpoint accepted unverified Stripe events ➜ Webhook signature verification
The API accepted requests from any domain ➜ Proper CORS configuration
Hardening only at the frontend form layer ➜ Server-side authorisation checks on API endpoints
Tests that only checked what the agent was told to check ➜ A human audit of the agent's output alongside the original Lovable code
"Choose the agent or an engineer" ➜ Both: the agent's valid improvements kept, the missing layers added

The tests all passed because the prompt said "harden for production", not "implement these specific security measures". LaunchStudio found four critical gaps in twenty minutes. Launch Ready Package, security audit of agent output and gap filling: live in 6 business days, €1,600. WerkStroom launched with both the agent's improvements and the security layer.

"The agent told me everything was secure. A human engineer found four critical gaps in twenty minutes. Both did useful work - but only one could tell me what was missing." - Ruben Peters

When your AI agent says "tests passing", what were the tests checking?

https://launchstudio.eu/en/blog/launchstudio-vs-ai-coding-agent-autonomous

#LaunchStudio #Manifera #AICodingAgent #VibeCoding #ProductionReady #SaaSSecurity #AIAgents
