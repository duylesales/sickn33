Myths about apps built fast in Bolt.

Joost Brinkman, an indie hacker in Eindhoven, built Draftpilot with Bolt over a long weekend: a tool that turns meeting transcripts into structured project briefs using an LLM. He posted it in two Slack communities and got 140 signups in five days. It felt like validation, right up until the OpenAI usage alert arrived.

MYTH: Knowing about the VITE_ prefix means you're safe from it.
FACT: Joost had read about it. But VITE_OPENAI_API_KEY was inlined into the client JavaScript, because the transcript call was made straight from the browser. Someone extracted it and used it for their own workload. The grep that found it took eleven seconds.

MYTH: RLS enabled means data is protected.
FACT: RLS was enabled on the transcripts table, with a USING (true) policy, which protects nothing.

MYTH: A redirect after payment confirms the payment.
FACT: The Stripe upgrade flow granted the paid plan on redirect, with no webhook listener at all.

MYTH: Fixing it means rebuilding the app.
FACT: The LLM calls moved behind a Supabase Edge Function with per-user rate limiting, RLS policies were rewritten against auth.uid(), and a signed webhook handler took over subscription state, with idempotency keyed on the event ID. Launch Ready: four working days, €1,850. Joost's front end was never opened.

"I knew about the VITE_ prefix. I'd read about it. I just never connected 'this gets inlined' with 'this is my credit card.' The grep took eleven seconds and I felt sick for the rest of the afternoon." - Joost Brinkman

What would a grep of your client bundle find?

https://launchstudio.eu/en/blog/bolt-built-it-fast-three-things-it-gets-wrong

#IndieHacker #AICoding #LaunchStudio #Manifera #ProductionReady #StartupGrowth
