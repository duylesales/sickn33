A visitor who knew privacy tooling opened the network tab on a design studio's website. Analytics was already running.

No consent choice had been made yet. Google Analytics fired on every page load anyway.

The site belonged to StudioLicht, a design studio. Vera Willemse, a founder in Terneuzen, built the marketing website with v0. It had a cookie consent banner that met every visual expectation: clear language, an accept button, a reject button, a link to the privacy policy. By any normal eyeball check, it looked compliant.

The visitor kept testing. Clicking "reject" changed the banner's appearance and nothing else. Analytics kept tracking every visitor who explicitly opted out, exactly like those who opted in. The reject button was purely cosmetic.

LaunchStudio restructured how the site loads scripts:
- analytics and any other non-essential scripts are held back completely until explicit consent is given,
- the reject action actually stops those scripts from loading, instead of just hiding the banner,
- consent state persists correctly across page visits, so returning visitors who rejected once aren't tracked again.

Script-gating implementation, consent state persistence and network-level verification: 3 business days, €500. StudioLicht's site now does, at the network level, exactly what its banner promises.

"I genuinely thought a cookie banner was a cookie banner - I had no idea 'reject' could be purely cosmetic. It's such a quiet way to be non-compliant without knowing it." - Vera Willemse

Have you checked what your site does when a visitor clicks "reject"?

https://launchstudio.eu/en/blog/cookie-consent-implementation-ai-website

#AINativeFounder #LaunchStudio #Manifera #GDPR #CookieConsent
