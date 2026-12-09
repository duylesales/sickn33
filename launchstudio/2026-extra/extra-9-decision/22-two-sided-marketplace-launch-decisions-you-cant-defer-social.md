Every Friday, Joris Bakker opened a spreadsheet and paid 140 tradespeople from his own business account.

Joris, a founder in Eindhoven, built VakStroom with Bolt over two months: a marketplace connecting Dutch homeowners with vetted specialist tradespeople. Liquidity came faster than expected: 140 tradespeople, and roughly 60 jobs a week by week eight. Buyer payments landed in the company account. Payouts were manual bank transfers.

Week nine broke it.

Two homeowners disputed jobs after their tradespeople had already been paid that Friday. One payout went to an IBAN with a transposed digit. And a bank compliance officer asked him a question about third-party funds that he couldn't answer well.

He had built a marketplace on top of his own bank account.

The rebuild was targeted, not total:
- Mollie Connect with split payments at authorisation,
- a proper transaction state machine with a seven-day release window,
- seller verification collected through the provider, instead of a Google Form,
- webhook handling that flags restricted accounts before a homeowner can book them.

Fixed price €5,200, live in 13 business days.

Friday payout runs disappeared entirely. The two open disputes were resolved from held funds, not Joris's own account. Tradesperson onboarding went from a three-day manual back-and-forth to a fifteen-minute self-service flow, and VakStroom added 90 suppliers the following month.

"I had built a marketplace on top of my own bank account and called it a platform. Nobody tells you that the money architecture is the product. It cost me one week to fix and it would have cost me the company to leave." - Joris Bakker

Where does the money in your marketplace sit between buyer and seller?

https://launchstudio.eu/en/blog/two-sided-marketplace-launch-decisions-you-cant-defer

#Marketplace #SaaS #LaunchStudio #Manifera #ProductionReady #Fintech
