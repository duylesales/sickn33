"No more queues" was the promise. Here's why it didn't hold, and what changed.

Lars Visser built Afhaalklaar with Lovable and Supabase: a PWA for bakeries and delis where customers order ahead and get a notification when their order is ready. Eleven shops used it. Yet many customers still waited at the counter, or came far too late, saying the notification never arrived. On Lars's Android phone, it always did.

BEFORE ➜ AFTER

iPhone users, about 60% of customers, ordered from Safari without installing the app, so web push could never reach them ➜ Customers choose push or SMS at checkout. iPhone users without the app see a short guide and default to SMS through a Dutch SMS provider
One subscription field per user, so only the last-used device got notified ➜ A table with one row per device, refreshed on each app open
A prompt regenerated the VAPID keys and older subscriptions silently died ➜ Stable VAPID keys in server secrets
The sending function ignored error responses ➜ Subscriptions removed on 404 or 410, and every send logged with its result
A later prompt swapped in a caching-only service worker with no push handler ➜ A Workbox-based service worker with a push handler
No idea what was delivered ➜ A simple dashboard showing delivery rates per channel

The result: more than 95% of "order ready" messages now reach customers, by push or SMS. Shop owners reported shorter queues within weeks, and the share of orders collected within 15 minutes of being ready rose from about half to over 80%.

6 business days. €2,000.

"My notification feature worked perfectly, on my phone. For most of my customers' customers, it didn't exist." - Lars Visser

Have you tested your notifications on an iPhone that never installed your app?

https://launchstudio.eu/en/blog/why-are-my-push-notifications-not-arriving

#PushNotifications #PWA #iOS #FoodTech #AIFounder #LaunchStudio #Manifera
