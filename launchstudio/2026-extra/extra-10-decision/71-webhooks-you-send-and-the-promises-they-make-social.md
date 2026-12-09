The slow endpoint that took down order creation (dramatized, real facts)

CUSTOMER: Can we get a webhook when an order is placed?
SOFIE: Sure. (Adds a call straight into the order-creation handler.) Done.
(Five months pass. The customer migrates their receiving system. It starts responding in 25 to 40 seconds, then timing out.)
CUSTOMER: Every order we place hangs for thirty seconds, then fails. On our busiest day.
SOFIE: The handler treats the failed delivery as an error... and rolls back the whole order.

Sofie Maes runs Bestelbon, an order-management tool for wholesale food suppliers, built in Cursor.

ENGINEER: Three more things. Your deliveries are unsigned, so the receiver can't verify they came from you.
SOFIE: And?
ENGINEER: No retries. Every transient failure in five months silently dropped an event. Reconciliation shows 61 orders missing from their system.
SOFIE: And the third?
ENGINEER: Another customer registered a webhook URL pointing at an internal address. Your product has been dutifully trying to reach it.

The rebuild:
- delivery moved to a background queue with exponential backoff over 24 hours,
- HMAC signatures with per-endpoint, rotatable secrets,
- unique event IDs and timestamps on every delivery,
- a customer-facing delivery log with manual replay,
- automatic disabling after sustained failure, and destination URL validation.

Order creation returned to well under a second, whatever the endpoint's health. Webhook delivery system rebuilt in 4 business days.

"One customer's slow server was making my product fail for that customer, and I had built it that way myself in about ten minutes." - Sofie Maes

Is your webhook call inside the request that creates the record?

https://launchstudio.eu/en/blog/webhooks-you-send-and-the-promises-they-make

#WebDev #API #SaaS #IndieHacker #LaunchStudio #Manifera
