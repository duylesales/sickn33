The webhook that billed twice (dramatized, real facts)

CLUB TREASURER (email): Kasper, why was my card charged twice for the same invoice?
KASPER: That shouldn't be possible. The app worked in every test I ran.

(Kasper brings SchemaGrip to LaunchStudio.)

ENGINEER: Found it within the hour. Your payment processor's webhook was retried after a brief timeout on your server.
KASPER: Shouldn't the retry get rejected as a duplicate?
ENGINEER: Only if something tells the database it's a duplicate. Your charges table has no unique constraint tying a charge to its invoice. So the retry created a second charge record for the same invoice, and the billing logic processed both.
KASPER: I accepted the schema Bolt's AI database designer suggested. It looked right. The tables made sense.
ENGINEER: It works. It just isn't correct. And the webhook handler has no idempotency key check either.
KASPER: So what changes?
ENGINEER: We add the missing constraint. We rewrite the handler to check for an existing charge before creating a new one. And we audit the rest of the schema: two other tables carry the same missing-constraint risk.

Kasper Bodegraven, a founder in Bodegraven, built SchemaGrip with Bolt: a member-billing tool for local associations. The double charge surfaced three weeks after launch. Schema audit, constraint fixes and webhook handler rewrite: 3 business days, €850. Duplicate charges are now rejected at the database layer, independent of the application code, and the treasurer was refunded within the day.

"I trusted the schema because the app worked. I didn't know 'works' and 'correct' were two different tests." - Kasper Bodegraven

What stops a retried webhook from charging your customer twice?

https://launchstudio.eu/en/blog/ai-for-db-schema-design

#AINativeFounder #LaunchStudio #Manifera #DatabaseDesign #AISaaS
