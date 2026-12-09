25 lines of webhook code that worked on localhost, step by step.

STEP 1: The build
Tim van Vliet, a founder in Eindhoven, built DocuScanAI with Cursor and Next.js: a micro-SaaS that extracts structured JSON from Dutch tax receipts. Stripe, Supabase auth, and a 25-line webhook route for checkout.session.completed. With Stripe CLI locally, everything fired in sequence.

STEP 2: The load test
Two days before his public launch on Indie Hackers and X, a simulated load test exposed the flaw. One synchronous request did everything: parse the body, look up the user in Supabase, call OpenAI for onboarding templates, send a Resend welcome email, then return 200 to Stripe.

STEP 3: The failure
Normally the chain took 4.5 seconds. Under concurrent events, or a momentary 8-second OpenAI latency spike, Stripe timed out and retried. With no idempotency checks, one simulated customer got three welcome emails and a credit balance incremented twice.

STEP 4: The re-architecture
In an emergency pre-launch review, LaunchStudio:
- reduced the endpoint to verifying the Stripe signature, saving the raw event with an idempotency_key in an incoming_events table, and returning 200 in under 45 milliseconds,
- moved business logic to a background worker that retries failed steps with exponential backoff,
- wrapped credit and subscription updates in atomic PostgreSQL transactions, with a unique constraint on idempotency_key.
His product logic stayed untouched. Launch Ready add-on: completed in 3 business days, €900.

STEP 5: Launch day
68 paying customers in 12 hours, all 68 checkout events processed with a 100% success rate and zero duplicates, despite a 15-minute OpenAI latency spike.

"I thought my 25 lines of webhook code were fine because they worked on localhost. LaunchStudio showed me that production traffic does not look like localhost. Having Manifera's senior engineers bulletproof my billing pipeline was the best €900 I spent on my startup." - Tim van Vliet

Does your webhook's response wait on a third-party API?

https://launchstudio.eu/en/blog/indie-hacker-webhook-reliability-case-study

#LaunchStudio #Manifera #WebhookReliability #StripeWebhooks #VibeCoding #IndieHacker #ProductionReady
