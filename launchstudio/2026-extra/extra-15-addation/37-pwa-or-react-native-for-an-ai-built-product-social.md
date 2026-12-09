✉️ Dear founder with a quote for "a real app" on your desk,

Sophie Kramer had one too: over €40,000 for native iOS and Android apps.

She runs a dog walking business in Utrecht and built Uitlaatplanner with Lovable and Supabase. Owners book walks, walkers check in at pick-up and drop-off with a photo and owners get updates. Several customers had asked for "a real app".

Before signing, she asked LaunchStudio for a second opinion. What she actually needed:
• Check-ins with photos and location
• Push notifications for owners
• Offline resilience for walkers in parks with poor reception
App store discovery didn't matter yet: every owner was an existing customer, invited by email.

And the real problems were in the web app: a cramped mobile layout, check-ins failing without signal, photo uploads without compression.

So instead of native, in 13 business days (€4,600):
🐕 A better mobile interface and a PWA with manifest, icons, offline check-ins queued in IndexedDB and compressed photos
🔔 Push notifications for installed PWAs, email as fallback, and an install guide for customers
📲 For walkers, who needed reliable background notifications, the PWA wrapped with Capacitor for native push and camera access, distributed only to them through TestFlight and Google Play internal testing
🔧 Backend prepared with secure token handling, API versioning and push token management

Owners installed the PWA quickly. Walkers use the Capacitor app daily. Missed check-ins dropped to near zero, for a fraction of the native quote.

"I almost spent forty thousand euros on an app my customers didn't need. What they needed was the web app working properly on their phones." - Sophie Kramer

Kind regards,
LaunchStudio

P.S. Sophie postponed the native decision until her planned expansion to other cities. That's allowed.

https://launchstudio.eu/en/blog/pwa-or-react-native-for-an-ai-built-product

#PWA #ReactNative #Capacitor #MobileApps #AIFounder #LaunchStudio #Manifera
