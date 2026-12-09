She asked the AI to fix a currency symbol. Here's what else changed. SpesaChiara, before and after.

Sofia Bianchi, based in Turin, built SpesaChiara with Lovable over several weeks: expense-report automation for small accounting teams. Late in development, expense totals sometimes showed the wrong currency symbol, so she asked her AI tool to fix it.

BEFORE ➜ AFTER

Wrong currency symbol on some totals ➜ Currency display corrected by the fix request
A summary component that worked ➜ The same request regenerated it and quietly changed how expense categories were grouped
A filtering feature that had worked correctly for two weeks ➜ Broken, with categories "disappearing" from a beta user's monthly view
Most of a weekend tracing it back ➜ LaunchStudio reviewing the full commit history in a pre-launch audit and finding the unintended regression
Broken filtering ➜ Correct filtering logic restored
No safety net for future AI fixes ➜ A lightweight version-checkpoint habit, so every fix can be diffed and rolled back

Nothing about the currency prompt suggested it would touch category filtering at all. That's exactly why it was so hard to find.

5 business days. €1,150.

"I asked it to fix a currency symbol. I didn't know that same request had quietly broken a feature I'd already tested and moved on from. I only found the connection because LaunchStudio actually looked at the history, not just the current bug." - Sofia Bianchi

After your last AI fix, did you check what else changed?

https://launchstudio.eu/en/blog/is-there-really-an-ai-that-fixes-code

#AINativeFounder #LaunchStudio #Manifera #CodeReview #AIRegressions
