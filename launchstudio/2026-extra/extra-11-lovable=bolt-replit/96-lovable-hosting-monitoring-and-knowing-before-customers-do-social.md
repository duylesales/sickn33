Nine days of door codes that never arrived. Sleutelkluis, phase by phase.

PHASE 1: Everything looks fine
Bram Kooistra built Sleutelkluis with Lovable, key-box and access code management for property managers with about 400 apartments and beach houses around Zandvoort and Haarlem. Guests get their door code by email the day before arrival. There was no monitoring of any kind. The site was up.

PHASE 2: The silent change
The email provider tightened its authentication requirements, and the sending domain's records no longer met them. Code emails were rejected at the receiving end, not visibly bounced. The application recorded them as sent.

PHASE 3: Nine days
Arriving guests got nothing. Property managers handled growing volumes of calls, assuming guests weren't checking their inboxes. Then one manager cross-checked with three guests: nothing had arrived, not even in spam.

PHASE 4: The fix, six business days
- Error tracking across frontend and server, sensitive fields scrubbed, immediately surfacing two unrelated failures, including large photo uploads failing since spring.
- Email authentication records corrected, delivery tested against four major providers.
- Delivery status fed back into the app, so a failed send is recorded against the booking, with an alert above a failure threshold.
- External uptime checks against a page that exercises the database.
- The nightly code-preparation job logged, with an alert if no run is recorded by 06:00.
- A business-level check comparing codes sent against expected arrivals, the signal that would have caught this in a day.
- Urgent alerts routed to Bram's phone, and a weekly review routine written down.
€2,900.

PHASE 5: Since
The business-level check has fired twice, once for a provider outage and once for a stopped booking import, both caught within hours. Two property managers cited the change when extending contracts.

"For nine days my product told me it had sent four hundred emails, and not one of them had been delivered. Nothing was down. Nothing errored. Guests were standing outside locked houses." - Bram Kooistra

Would you know today if your most important email stopped arriving?

https://launchstudio.eu/en/blog/lovable-hosting-monitoring-and-knowing-before-customers-do

#Monitoring #Lovable #EmailDeliverability #Hospitality #LaunchStudio #Manifera
