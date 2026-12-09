Built with Vite and calling a paid API? Tick what's true:

☐ Your API key is in a variable starting with VITE_
☐ You think VITE_ just means "this is a Vite project"
☐ The frontend calls the AI provider directly
☐ Other secrets (email API key, database password, webhook secret) use the same prefix
☐ Nobody has checked the compiled JavaScript bundle for credentials

How many did you tick? Kasper van Dijk ticked all five, until a beta tester mentioned, in passing: "By the way, I can see your OpenAI key in the page source."

Kasper, an indie hacker in Leiden, built KenMerk with Cursor: a brand analysis tool using OpenAI's API to analyse website copy and generate positioning reports. His VITE_OPENAI_API_KEY was embedded in the compiled bundle, readable by any visitor. In the three weeks it was exposed, someone, or a bot, ran up $340 in unauthorised OpenAI charges. Kasper rotated the key immediately, but didn't know how to restructure the code so it wouldn't happen again.

LaunchStudio:
✔ Moved OpenAI calls behind a Supabase Edge Function that holds the key in server-only environment variables and proxies the request, so the frontend never sees it
✔ Audited every other environment variable
✔ Moved three more secrets (SendGrid API key, a database admin password and a webhook signing secret) from client-prefixed to server-only

Launch Ready Package, environment variable audit and API route restructuring: live in 3 business days, €900. Zero credentials exposed in the frontend bundle.

"I didn't know VITE_ meant 'visible to everyone.' I thought it meant 'this is a Vite project.' Three weeks of my API key being public cost me $340 and taught me a lesson I should have learned before deploying." - Kasper van Dijk

What would a visitor find if they searched your page source for "key"?

https://launchstudio.eu/en/blog/environment-variable-mistake-exposes-api-keys

#LaunchStudio #Manifera #APIKeySecurity #VibeCoding #IndieHacker #MVPSecurity #CursorAI
