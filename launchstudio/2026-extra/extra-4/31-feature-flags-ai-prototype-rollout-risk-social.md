RoosterFlex and the bug nobody could switch off, step by step.

STEP 1: The new feature
Wessel Groen built RoosterFlex with Cursor: employee scheduling SaaS for shift-based teams in the Hengelo region. The core scheduling engine worked well. A few weeks after launch he added shift swaps, which were supposed to check that a swap kept both employees under their contracted weekly hour limits.

STEP 2: The subtle bug
The comparison checked against the wrong reference value. Swaps that pushed someone over their legal labour-hour cap were silently approved instead of flagged for manual review.

STEP 3: No off switch
The feature had gone live to 100% of users at once. No flag, no staged rollout. The only way to stop it was a hotfix and a deploy, roughly 15 minutes during which more swaps kept getting approved.

STEP 4: The damage
Seven scheduling violations auto-approved across three customer accounts. Each needed a manual correction and an apology email.

STEP 5: The fix
LaunchStudio rebuilt the swap approval with the correct hour-limit comparison. More importantly, it put this and every other state-changing workflow behind a lightweight feature flag system: a Postgres table and a small admin toggle Wessel can use from his phone. New logic now rolls out to 10% of accounts first, with an instant off switch that needs no deploy. Shift-swap logic fix plus feature flag infrastructure across three core workflows: 6 business days, €950.

Wessel now ships new scheduling logic weekly instead of quarterly.

"I used to be terrified of shipping anything that touched approvals. Now if something looks off, I turn it off in ten seconds and fix it without customers even noticing." - Wessel Groen

If a new feature misbehaved right now, how fast could you switch it off?

https://launchstudio.eu/en/blog/feature-flags-ai-prototype-rollout-risk

#AINativeFounder #LaunchStudio #Manifera #FeatureFlags #RolloutRisk
