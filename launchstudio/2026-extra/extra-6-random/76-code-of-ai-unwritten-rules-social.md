Trusting your AI coding tool to pick sensible defaults? Tick what's true:

☐ You assume it chooses "restrict first, open up only when asked", like a careful engineer
☐ You never specified detailed permission rules for most of your app's data
☐ The app works exactly as demoed, so you've assumed the defaults are fine
☐ You've only ever tested the app through its interface
☐ Nobody has inspected your database configuration directly

How many did you tick? Yara Loman ticked all five.

Yara, a founder in Zwijndrecht, built EthiekGids with Bolt: a compliance-training app for corporate clients. At nearly every ambiguous decision point, Bolt chose the fastest, least-restrictive option, not the cautious one. Several database tables ended up with broader read access than any feature required. Nothing broke visibly. It only showed when Yara, preparing for a corporate client's security questionnaire, had someone inspect the database configuration directly.

LaunchStudio audited every table and endpoint for this specific pattern of least-restrictive defaults, instead of testing feature by feature:
✔ Database permissions reset to the minimum each feature actually needed
✔ Access controls tightened table by table
✔ Every change documented, so Yara's clients could see exactly what had been corrected

Full permissions audit and reconfiguration: 5 business days, €1,100. EthiekGids passed the client's security questionnaire on the next attempt.

"I thought caution was the default. It turned out speed was, and nobody had told me." - Yara Loman

Has anyone looked at your database permissions directly, not through the app?

https://launchstudio.eu/en/blog/code-of-ai-unwritten-rules

#AINativeFounder #LaunchStudio #Manifera #DataSecurity #AIDefaults
