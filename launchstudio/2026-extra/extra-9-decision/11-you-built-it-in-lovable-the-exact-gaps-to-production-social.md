"Almost live" in Lovable, and what it was hiding. Loopbaanlab, step by step.

STEP 1: The build
Sanne Vermeulen, a career coach in Utrecht, built Loopbaanlab with Lovable over six weekends: a platform where coaches store client notes, session recordings and progress plans.

STEP 2: The pressure
Eleven coaches ready to pay €29 a month, and a launch date already announced on LinkedIn.

STEP 3: "Is it safe?"
She kept asking people and getting shrugs.

STEP 4: The review
Three real gaps:
- RLS was disabled on the client_notes table, so any logged-in coach could request another coach's notes directly from the database.
- The plan-level check gating Pro features existed only in the React code.
- Stripe marked users as paid on redirect, with no webhook listener at all, so a failed payment that still redirected would produce a free Pro account.

STEP 5: The fix
Database-level isolation between coaches, server-verified plan checks, and signed Stripe webhooks handling upgrades, cancellations and failed renewals, plus a move to her own domain with proper email records. Launch Ready: live in 8 business days, €2,400.

STEP 6: The launch
Loopbaanlab launched with the front end Sanne designed left completely untouched.

"I kept asking people 'is it safe?' and getting shrugs. The moment someone showed me the actual table with security switched off, I understood in ten seconds why I couldn't launch. I'd have been storing therapy-adjacent notes in an unlocked cabinet." - Sanne Vermeulen

Have you actually looked at whether RLS is switched on for your most sensitive table?

https://launchstudio.eu/en/blog/you-built-it-in-lovable-the-exact-gaps-to-production

#AICoding #NoCode #LaunchStudio #Manifera #ProductionReady #FounderLife
