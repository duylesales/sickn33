One curious founder, one open browser tab. MarketWeigh, before and after.

Joost van Dijk built MarketWeigh in Alkmaar, an idea he'd carried since watching the logistics behind Alkmaar's cheese market up close: a SaaS tool for small regional food producers and market vendors to manage inventory weights, pricing and invoicing. He built it in Bolt in roughly two weeks and onboarded eleven paying vendors within the first month. Then a fellow founder, poking around out of curiosity, opened developer tools on the public site.

BEFORE ➜ AFTER

A live Stripe secret key visible in the browser's network requests ➜ All payment logic moved to a proper server-side layer
A key that could have been used to issue refunds or pull transaction data ➜ Every exposed credential rotated
Two more exposed instances, involving a mapping API key ➜ Found in a codebase-wide audit and fixed
Credentials anyone could read ➜ Zero client-exposed credentials, verified in a follow-up scan

It was a well-intentioned founder who found it. It might not have been.

5 business days. €1,400.

"Someone could have drained transactions from eleven small businesses because of a mistake I didn't even know was possible to make." - Joost van Dijk

What would someone find if they opened developer tools on your site?

https://launchstudio.eu/en/blog/bolt-ai-alkmaar

#AINativeFounder #LaunchStudio #Manifera #BoltAI #Alkmaar
