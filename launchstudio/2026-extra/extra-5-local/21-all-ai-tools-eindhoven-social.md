Circuo: how a "very convincing demo" became a product, stage by stage.

STAGE ONE: Two weeks of evenings
Ilona Peters built Circuo in Eindhoven with Lovable: an IoT monitoring dashboard for small manufacturing floors. The frontend was polished.

STAGE TWO: Pilot interest
Two Brainport-region manufacturers asked to pilot it.

STAGE THREE: Onboarding exposes the gap
Circuo's database had no row-level security. Any authenticated user could query another company's sensor data by changing an ID in the URL. The demo never showed it, because the demo only ever had one account.

STAGE FOUR: The fix underneath
LaunchStudio's engineers audited the Supabase schema, implemented row-level security policies scoped to each company's account, and rebuilt the authentication flow so sessions couldn't leak across tenants. Exposed API keys moved out of client-side code into a secured backend layer. Ilona's Lovable-built frontend wasn't touched. 6 business days, €1,450.

STAGE FIVE: Live, and growing
Circuo went live with both pilot manufacturers within the same month. Ilona then signed a third client after passing its security questionnaire, which the original build would have failed outright.

"I thought I'd built a finished product. I'd actually built a very convincing demo. LaunchStudio didn't touch my design - they fixed the part I didn't know was broken." - Ilona Peters

How many accounts has your app ever been tested with?

https://launchstudio.eu/en/blog/21-all-ai-tools-eindhoven

#AINativeFounder #LaunchStudio #Manifera #RowLevelSecurity #Eindhoven
