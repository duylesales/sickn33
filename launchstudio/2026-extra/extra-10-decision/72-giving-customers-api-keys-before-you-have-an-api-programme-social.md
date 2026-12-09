A letter to the founder who just generated a customer's first API key

Dear founder,

That key took five minutes to create. Check what it can do.

Daan Verhoeven runs Voorraadsync, a stock-synchronisation tool for online retailers, built in Lovable. A customer wanted to push stock levels from their warehouse system, so he generated a key, stored it in a table and checked incoming requests against it.

Eleven months later, four customers held keys. A review before an enterprise deal found:
- keys stored in plain text, so anyone with database access held working credentials for four customer accounts,
- no scope, so a key meant to update stock levels could delete products, change prices and remove users,
- no rate limits; one customer's retry loop had been sending around 40,000 requests an hour for three weeks, the real cause of the periodic slowness Daan had been investigating separately,
- two of the four keys unused for over six months, belonging to decommissioned integrations nobody had revoked.

The fix: keys hashed with a displayed prefix, read and write scoping at creation, named keys with last-use tracking and instant revocation, per-key rate limits with a lower ceiling on expensive endpoints, and a /v1 prefix with a written stability commitment. All four keys were rotated, and the periodic slowness disappeared. API key management, scoping and rate limiting: 3 business days.

"I gave someone a key in about five minutes. It turned out I had also given them the ability to delete their own company's product catalogue, and given myself no way to tell whether anyone was still using it." - Daan Verhoeven

Scope it before you send it,
The LaunchStudio team

P.S. Do you know when each of your customers' API keys was last used?

https://launchstudio.eu/en/blog/giving-customers-api-keys-before-you-have-an-api-programme

#API #SaaS #DevSecurity #IndieHacker #LaunchStudio #Manifera
