Caching myths that kept a VAT fix away from market traders for days.

Noor El Amrani built Marktkraam with Lovable and Supabase: a PWA market traders use on their phones to record sales, track stock and see daily takings. About 180 traders across several weekly markets used it, most with the app installed on their home screen. A bug calculated VAT wrongly on some items. Noor fixed it with a prompt, deployed within the hour and announced the fix.

MYTH: Deployed means delivered.
FACT: Five days later, traders were still reporting wrong totals.

MYTH: A service worker just makes your app faster.
FACT: The one generated in an earlier prompt cached index.html cache-first and never checked for updates, so installed apps kept running the old code.

MYTH: "Cache everything" is a safe CDN setting.
FACT: Cloudflare's rule also cached HTML for four hours, and the server sent the same one-week cache header for all files.

MYTH: Old clients are only a display problem.
FACT: With traders on different versions, VAT figures in shared reports didn't match, and the old version kept writing incorrect values into the database.

The fix, by LaunchStudio, in 5 business days for €1,800: a Workbox service worker that checks for updates on launch and shows "New version available" with a reload button. HTML revalidated on every request, hashed assets cached for a year, HTML excluded from the Cloudflare rule. A version endpoint checked when the app regains focus. VAT calculated on the server, so even an outdated client can't write wrong totals, and affected records recalculated. The version number now visible in settings.

The result: the next release reached over 95% of active traders within a day, without anyone clearing a cache. Totals in shared reports have been consistent since.

"I kept telling traders the fix was live. On their phones, it wasn't. Now I can see exactly which version everyone runs." - Noor El Amrani

Do you know which version your users are running right now?

https://launchstudio.eu/en/blog/why-do-users-still-see-the-old-version-after-a-deploy

#PWA #Caching #ServiceWorker #Cloudflare #AIFounder #LaunchStudio #Manifera
