"Build a Zapier integration" vs what it actually took. Aanmelder, before and after.

Guusje van Dam runs Aanmelder, an event-registration tool for trade associations, built in Cursor. Eleven customers had requested integrations with a mix of mailing tools, CRMs, accounting packages and one bespoke membership system. Building each directly was out of the question, so she scoped a Zapier connector. The connector was straightforward. The prerequisites weren't.

BEFORE ➜ AFTER

Registrations retrievable only through an endpoint returning everything, with no ordering or cursor, so a polling trigger would miss records under load ➜ Cursor-based listing endpoints with stable ordering
Different field names for the same object across endpoints ➜ Consistent field naming
Generic 500 errors with no message ➜ Meaningful validation errors
Access only through a session cookie, unusable for a non-technical person ➜ API key authentication
No push events ➜ Outgoing webhooks for the four events worth triggering on
Eleven separate integration requests ➜ Ten satisfied by the Zapier listing; the eleventh handled by that customer's own developer using the same webhooks

About three weeks of work in total, of which the connector definition took around three days. API preparation and webhook delivery: 8 business days, with the connector definition and review following.

"I thought I was building a Zapier integration. I was actually building the API I should have had, and the Zapier part was the easy few days at the end." - Guusje van Dam

Is your API ready for a no-code connector, or only for your own frontend?

https://launchstudio.eu/en/blog/zapier-make-and-the-no-code-integration-question

#Zapier #API #SaaS #NoCode #LaunchStudio #Manifera
