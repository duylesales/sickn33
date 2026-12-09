An AI feature, bolted onto a live product (dramatized, real facts)

WILLEMIJN: BoekhoudGemak has several hundred paying customers. We're adding an AI expense-categorisation feature, built with Cursor, that learns from each customer's historical spending.
ENGINEER: How does it read the transaction data?
WILLEMIJN: It queries the existing transaction database directly.
ENGINEER: With which permissions?
WILLEMIJN: A broader scope than the rest of the app. It made the feature quicker to build.
ENGINEER: Has anyone checked that scope against your existing data access rules?
WILLEMIJN: Not specifically. We treated it like any other feature.
ENGINEER: It isn't. It touches the same sensitive data your whole product is carefully built around. And here it's not a handful of prototype test accounts. It's several hundred customers' live financial data.
WILLEMIJN: So we fix it before general release.
ENGINEER: We tighten the AI feature's database access to the same per-customer isolation the rest of BoekhoudGemak already enforces.

Willemijn Dekkers, a founder in Haarlem, got that targeted review of the new AI feature's data access from LaunchStudio before general release: 4 business days, €1,050.

"We treated the AI feature like any other feature we'd shipped before, and it genuinely wasn't - it touched the same sensitive data our whole existing product was built carefully around, with a permission shortcut nobody had specifically checked against." - Willemijn Dekkers

Does your new AI feature follow the same data rules as the rest of your app?

https://launchstudio.eu/en/blog/ai-in-app-bolt-on-feature-vs-ai-native-product

#AINativeFounder #LaunchStudio #Manifera #DataSecurity #AIFeatures
