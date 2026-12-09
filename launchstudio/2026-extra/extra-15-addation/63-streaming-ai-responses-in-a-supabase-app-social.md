Beleidsassistent: a conversation about an AI bill (dramatized, real facts)

SARAH: My assistant helps HR managers draft and explain workplace policies, like leave, remote work and expenses, based on Dutch employment rules and each company's own handbook. Customers love how the answers stream in. So why is the AI bill so high?

ENGINEER: Let's look. Your frontend calls the model provider directly, with the API key embedded in the bundle.
SARAH: That's bad.
ENGINEER: We're rotating it immediately. Next: streams run to completion even when users navigate away. Long policy drafts are often abandoned halfway, and you pay for the rest.
SARAH: Anything else?
ENGINEER: The handbook is loaded by an ID from a client parameter, with a privileged key. Any user could reference another company's handbook.
SARAH: Oh no.
ENGINEER: Responses are saved from the browser after streaming, so a closed tab leaves a conversation without an answer. The Markdown renderer allows raw HTML. And behind the CDN, streams sometimes arrive all at once after twenty seconds.

SARAH: What's the fix?
ENGINEER: One Supabase edge function. It verifies the session, loads the handbook with the user's identity so Row Level Security applies, and checks monthly usage limits. It streams server-sent events, passes the client's abort signal through to the provider and caps output length. Final responses, token usage and status are saved server-side. Interrupted answers are marked and can be retried without extra credits. Plus rendering without raw HTML, adjusted CDN and compression settings, and rate limits per user and per company.
SARAH: How long?
ENGINEER: 8 business days. €3,100.

Epilogue: AI costs fell by roughly 45% in the first month, mainly through cancellation and output caps, while usage kept growing. First tokens now appear in under a second in production. The cross-company handbook exposure was closed before any customer noticed.

"Streaming made the assistant feel magical. It also made it very easy to pay for answers nobody was reading, and to show the wrong company's handbook." - Sarah Lindeman

Does your stream stop when your user does?

https://launchstudio.eu/en/blog/streaming-ai-responses-in-a-supabase-app

#AIStreaming #Supabase #LLM #HRTech #AIFounder #LaunchStudio #Manifera
