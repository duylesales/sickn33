A medical student found Jonas's API key in the network tab, and used it to translate 40 textbooks over a weekend.

Jonas, a developer in Berlin, had built an AI translation app for local clinics. Doctors paste German medical notes, and the Anthropic API produces patient-friendly summaries in Turkish and Arabic. To move fast, he called Anthropic straight from his React frontend.

In his first month, a tech-savvy medical student spotted the key in the browser's network tab, copied it, and ran 40 massive textbooks through it. Jonas woke up to a $2,200 API bill.

Then he realised something worse. He was sending patient names directly to Anthropic, a massive HIPAA/GDPR violation. He took the app offline immediately and brought in LaunchStudio.

The team rebuilt the routing layer on Supabase Edge Functions. Every Anthropic key came out of the frontend and went into the Supabase vault. A new Edge Function intercepts each doctor's request, verifies an active subscription through Stripe, and uses a regex and lightweight named-entity pass to redact patient names and dates of birth before the text reaches Anthropic. When the summary comes back, the real names are put back in. €3,500 for Edge Function routing and PII sanitisation, completed in 8 business days.

Jonas relaunched one week later, with his API keys invisible to the frontend. Because personal data was stripped before it reached the LLM, he passed a strict data-privacy audit from a major Berlin hospital network and won a €40,000 enterprise contract.

"LaunchStudio's Edge Function architecture saved my business. Without their middleman logic, I was bankrupt and legally exposed." - Jonas

What can someone see in your app's network tab right now?

https://launchstudio.eu/en/blog/supabase-edge-functions-ai-routing

#LaunchStudio #Manifera #AISaaS #HowtoBuildAppWithAIa #TechFounders
