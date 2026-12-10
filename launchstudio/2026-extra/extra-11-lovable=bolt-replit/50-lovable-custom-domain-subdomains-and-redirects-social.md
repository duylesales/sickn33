Myths about domains, subdomains and staging.

Wouter Claassen runs Zaalplanner, a venue-booking tool built in Lovable for community centres and sports halls around Tilburg. The marketing site and the app both sat on the root domain. A staging copy had been set up months earlier at an address nobody had thought about since.

MYTH: Nobody will find your staging site.
FACT: A prospect searching for the product found staging first, full of test bookings with real-looking names, because nothing stopped it being indexed. It's now behind a password, excluded from indexing, and the indexed pages were removed through Search Console. They disappeared from search within three weeks.

MYTH: Moving part of the app to a subdomain is just a DNS change.
FACT: A venue manager found that logging into the app signed her out of the booking calendar. Cookie configuration hadn't been adjusted. The app now sits deliberately on app., with sessions scoped to the parent domain so both halves share a login.

MYTH: Once certificates work on your laptop, they work.
FACT: Certificates were verified across all four hostnames, on a phone over mobile data, with the canonical form fixed by permanent redirects and the original preview address redirected.

MYTH: Domain structure is a one-off fix.
FACT: Wouter now has a written structure. When he added a documentation site two months later, he applied it without thinking. A sending subdomain with authentication records also improved email deliverability. €1,600, completed in 3 business days.

"A prospect found my test environment before they found my product, and it was full of fake bookings with real-sounding names. That was a memorable morning." - Wouter Claassen

Can Google find your staging environment?

https://launchstudio.eu/en/blog/lovable-custom-domain-subdomains-and-redirects

#DNS #CustomDomain #DevOps #WebSecurity #LaunchStudio #Manifera
