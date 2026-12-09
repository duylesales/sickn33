A five-star delivery that wasn't production-safe. GrensCheck, step by step.

STEP 1: The product
Roeland Vissering, a former customs broker in Rotterdam, built GrensCheck with Cursor: an AI tool helping small e-commerce sellers calculate cross-border duty and VAT before shipping.

STEP 2: The hire
To let sellers pay for reports in-app, he hired a "Top Rated Plus" freelancer from a major platform, chosen for a portfolio full of Stripe integrations and a spotless five-star history.

STEP 3: The delivery
Exactly what the job post asked for: a working checkout flow, on time, within budget, closed with a glowing mutual review.

STEP 4: The double charge
Three weeks after launch, a seller reported that a webhook retry after a network blip had charged her card twice for the same report. Idempotent webhook handling wasn't in the job description, and nobody involved knew to ask for it by name.

STEP 5: The audit
Roeland brought GrensCheck to LaunchStudio to find what else the original scope had missed. The double charge was one of three gaps:
- no idempotent handling of webhook retries,
- missing webhook signature verification, so a forged request could trigger false "payment confirmed" states,
- refunds not reconciled against Stripe's actual ledger at all.

STEP 6: The rebuild
The payment layer rebuilt with idempotency keys, verified webhook signatures and ledger reconciliation. Launch & Grow Package, payment integrity and reconciliation: live in 11 business days, €2,600.

STEP 7: The result
All three gaps closed before a second seller ever noticed.

"The badge told me he was good at his job. It just wasn't the job I actually needed done. Nobody's rating system was built to catch that difference." - Roeland Vissering

Did your job description name the things you didn't know to ask for?

https://launchstudio.eu/en/blog/launchstudio-vs-vetted-expert-badge-freelance-platform

#VettedFreelancer #AINativeFounder #LaunchStudio #Manifera #StripeIntegration #ProductionReady
