A salon owner opened her dashboard and, for a moment, saw appointments that weren't hers. Another salon's clients. Their names. Their phone numbers.

Kapperplanner is Rik Smeets's booking app for hair salons, built with Lovable and Supabase: a public booking page per salon and a dashboard for staff. To make the public pages faster, a friend had put Cloudflare in front of everything, with a "Cache Everything" rule and Flexible SSL.

Within days, things went sideways. Some staff were stuck in a login loop. One owner saw the other salon's appointments. Mollie deposit webhooks failed, because Cloudflare's bot protection challenged them. And bots started making fake bookings on several public pages.

LaunchStudio sorted it out in 5 business days (€1,900):
🔒 SSL switched to Full (strict), ending the login loops
🧹 The broad cache rule removed. Only static assets and the booking pages' shared assets cached, app responses sent with "private, no-store" and excluded
🧯 Edge caches purged, and the incident assessed for data exposure
💳 Webhook paths excluded from bot challenges, protected by signature verification
🤖 Turnstile on the booking form with server-side verification, rate limits on login and booking endpoints
🌐 The app hostname on Vercel set to DNS-only, email records checked and preserved

The login loops and the cross-salon exposure stopped immediately. Deposits processed again. Bot bookings fell to nearly zero, and the public pages stayed fast thanks to asset caching. Rik documented the configuration so the next change won't repeat it.

"Cloudflare was meant to make my app faster. Configured wrongly, it made it leak. Configured properly, it does both jobs it should." - Rik Smeets

Is Cloudflare caching your logged-in pages?

https://launchstudio.eu/en/blog/cloudflare-in-front-of-your-ai-built-app

#Cloudflare #WebSecurity #Lovable #Caching #AIFounder #LaunchStudio #Manifera
