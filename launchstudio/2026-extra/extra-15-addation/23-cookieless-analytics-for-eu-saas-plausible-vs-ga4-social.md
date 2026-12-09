🔍 CASE FILE: The analytics that tracked before asking

THE PLATFORM
Studiemaatje, by Laura Hermans in Leiden. Secondary school students book online study coaching. App built in Lovable, marketing site in Framer, Google Ads running for study help terms.

HOW IT WAS SET UP
Laura asked Lovable to "add Google Analytics" and installed a free consent banner template on the Framer site.

THE COMPLAINT
A parent who worked in privacy compliance emailed:
• Google Analytics loaded in the app before any consent choice
• The marketing site's banner had only an "OK" button
• The app had no banner at all
With many users being minors, this was serious.

THE SECOND PROBLEM
Analytics showed only around 40% of the visits in the hosting logs. Laura couldn't see where students dropped out of booking.

THE FIX (LaunchStudio, 6 business days, €1,750)
• The hard-coded GA snippet removed
• Plausible on both the Framer site and the app, with booking funnel events from landing page to confirmed first session
• Product events in Supabase per account, without personal data in event properties
• For Google Ads: the Google tag through a consent platform with Consent Mode, a genuine reject option and consent shared across both domains
• Conversions sent only for completed bookings
• Every tool and its purpose listed for the privacy policy

THE FINDINGS
Close to complete funnel data. Half of the drop-off happened at a timezone selection step, which was quickly simplified. Booking completion rose about 15% over two months, and Ads conversion reporting, with modelling, stabilised within weeks.

STATEMENT
"I thought analytics meant pasting a Google snippet. Doing it properly gave me better data and a reply I could send to that parent with confidence." - Laura Hermans

Plausible or GA4? The full comparison:

https://launchstudio.eu/en/blog/cookieless-analytics-for-eu-saas-plausible-vs-ga4

#Analytics #Plausible #GA4 #GDPR #EdTech #LaunchStudio #Manifera
