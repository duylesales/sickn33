A recipe swap that ignored the allergy list. MaaltijdPlan, before and after.

Iris Bosch built MaaltijdPlan with Bolt: a meal planning and grocery list app for busy households around her home city of Gouda. Users set dietary restrictions and allergens once during onboarding, and the weekly planner respected them correctly. Iris was proud of a newer feature: an AI-assisted "swap this recipe" button. Then a user with a flagged nut allergy pressed it, and got a recipe containing almonds. She caught it before cooking. She didn't trust the app again, and told Iris exactly why she was cancelling.

BEFORE ➜ AFTER

The swap query matched cuisine and prep time, but the planner's allergen filter was never wired in ➜ Allergen filtering centralised into one shared function
Each feature filtered (or didn't) on its own ➜ Planner, swap, regenerate and grocery list all call the same check before returning results
A new feature could silently bypass the allergy list ➜ Future features can't accidentally skip it
No safety net in the build ➜ An automated test that fails the build if any recipe-serving code path skips the allergen check

Cross-feature allergen audit and centralised filtering fix: 5 business days, €950.

"I genuinely thought I'd built a safe app because the main planner worked. I had no idea a feature I was proud of was the one putting users at risk. LaunchStudio didn't just fix the bug, they showed me the exact pattern to avoid every time I add something new." - Iris Bosch

Does every feature in your app apply your safety rules, or only the first one you built?

https://launchstudio.eu/en/blog/recipe-meal-planning-ai-app-allergen-data-accuracy

#AINativeFounder #LaunchStudio #Manifera #FoodTech #AISecure
