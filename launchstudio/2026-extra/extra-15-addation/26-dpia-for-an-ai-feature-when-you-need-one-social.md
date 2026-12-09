💼 Schuldwijzer's AI assistant, in numbers

1 case management tool for debt counselling organisations, built with Cursor and Supabase by Fatima Ouali, a former debt counsellor in Zaandam. Counsellors track clients' debts, creditors, payment plans and documents.

1 AI assistant that answered questions about a client's situation and drafted letters to creditors.

1 municipal debt counselling service that wanted to use it. Its privacy officer required a DPIA.

Several high-risk criteria met at once: vulnerable clients, data on income, health affecting payment capacity and family circumstances, and new technology.

What the DPIA work found:
0 limits on retrieval. The assistant pulled documents from the whole organisation, not just the counsellor's caseload.
0 processing agreements for the US endpoint receiving prompts.
∞ log retention for full prompts and answers.
0 review required before an AI-drafted letter went out.

What LaunchStudio changed (12 business days, €4,400):
→ Retrieval limited to documents the counsellor may see, enforced by Row Level Security on the underlying queries
→ An EU endpoint under a processing agreement, no training use
→ Unneeded identifiers stripped from prompts
→ Logs reduced to metadata, 30-day retention
→ Every drafted letter reviewed and edited by a counsellor before sending, with clear AI labelling
→ Instructions inside uploaded documents treated as data, not commands
→ A DPIA input pack on data flows, measures and limitations

The result:
✅ The municipality's DPIA found residual risks acceptable
👥 25 counsellors using Schuldwijzer
⏱️ Around 1 hour a day saved on letters
✉️ 0 letters sent without review

"My clients are often in the most stressful period of their lives. The AI had to be helpful without ever being careless with their information." - Fatima Ouali

Adding AI to an app with sensitive data?

https://launchstudio.eu/en/blog/dpia-for-an-ai-feature-when-you-need-one

#DPIA #ResponsibleAI #GDPR #GovTech #AIFounder #LaunchStudio #Manifera
