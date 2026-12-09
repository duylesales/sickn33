A restaurant placed its order on Monday morning. The confirmation came through. The warehouse never saw it.

That's what Ilse Vermeer's customers started running into. She built Groothandelportaal with Cursor and Supabase, a B2B ordering platform where restaurants and shops order from food wholesalers. Wholesalers wanted orders sent automatically to their warehouse and accounting systems, so Ilse asked Cursor to add webhooks.

The agent added a database trigger that called each wholesaler's URL directly whenever an order row changed. It looked like one line of work.

In practice:
• When a wholesaler's warehouse system was slow, ordering slowed for that wholesaler's customers. When it was down, orders failed
• No signatures, so wholesalers couldn't verify the webhooks
• No retries, so events sent during outages were lost
• Payloads contained full order rows, internal margin fields included
• The URL field accepted any address, even internal ones, which could make the platform's servers send requests into private networks

LaunchStudio rebuilt it in 13 business days (€5,100):
📥 An events table written in the same transaction as the order change, with a worker delivering from a queue, short timeouts and exponential backoff over 24 hours
✍️ HMAC-SHA256 signatures with per-endpoint secrets, in a format compatible with Standard Webhooks
🛡️ HTTPS-only URLs checked against blocked private and metadata ranges at registration and delivery, redirects disabled, the worker isolated
📦 Payloads with customer-facing order fields only
⚙️ A settings screen with event selection, secret rotation, delivery logs and replay

Ordering no longer depends on wholesalers' systems. No events lost since. Two wholesalers integrated within a week using the documentation, and the SSRF risk was closed before anyone exploited it.

"I thought webhooks were a single line of code. They turned out to be a small product of their own, with security risks I'd never have spotted." - Ilse Vermeer

Adding webhooks to your SaaS?

https://launchstudio.eu/en/blog/outgoing-webhooks-for-your-saas-customers

#Webhooks #APIs #B2BSaaS #AppSecurity #AIFounder #LaunchStudio #Manifera
