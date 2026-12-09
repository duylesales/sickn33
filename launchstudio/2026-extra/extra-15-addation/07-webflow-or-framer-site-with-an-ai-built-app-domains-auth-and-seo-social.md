✉️ Dear founder with a Framer site and a Lovable app,

Your marketing site probably looks great. Charlotte Verbeek's did too. She launched Verlofwijzer, a leave planning tool for small companies, from Utrecht. The Framer site ranked well for several Dutch HR terms, and the "Probeer gratis" button linked to her Lovable app on a preview URL.

Her analytics showed hundreds of sign-up clicks a month and only a few dozen accounts.

So she tested it on her phone, as a stranger would. Here's what she found, and what you might find too:
• Confirmation emails linked to an old preview address that no longer worked
• Google sign-in showed an unfamiliar app name and a warning
• The login page appeared in Google above her pricing page
• Analytics stopped at the button click
• The app used a different font and colours from the site

Nothing was broken in either tool. The leak was between them.

In 5 business days (€1,650), LaunchStudio moved the app to app.verlofwijzer.nl on Vercel, with the DNS record added next to Framer's and email settings untouched. Supabase Auth redirect URLs were updated and preview entries removed. The Google consent screen got the right name and logo. App routes got noindex, analytics ran across both domains with sign-up and activation events, consent was shared across subdomains and the app adopted the site's design tokens.

The next full month, confirmed accounts went from about 11% of sign-up clicks to 46%.

"Each tool worked perfectly on its own. The leak was in the space between them, and I would never have found it myself." - Charlotte Verbeek

Kind regards,
LaunchStudio

P.S. Click your own sign-up button on a phone today. Then open the confirmation email.

https://launchstudio.eu/en/blog/webflow-or-framer-site-with-an-ai-built-app-domains-auth-and-seo

#Framer #Webflow #Lovable #SEO #AIFounder #LaunchStudio #Manifera
