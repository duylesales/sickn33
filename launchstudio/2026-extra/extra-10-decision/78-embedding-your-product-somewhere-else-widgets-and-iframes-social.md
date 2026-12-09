The booking widget that worked everywhere except where real visitors were. Boekmoment, step by step.

STEP 1: The widget
Milan Novak runs Boekmoment, a booking tool for salons and small clinics, built in Lovable. The widget was a script embed that inserted a form into the customer's page and used a cookie to remember half-finished bookings across page loads.

STEP 2: The testing
His own site, plus two customer sites. Both on WordPress, both in Chrome.

STEP 3: The complaints
After launch, salons reported customers saying the form "forgot everything" when they navigated away and came back.

STEP 4: The cause
In that context, the cookie was a third-party cookie, blocked outright in Safari and Firefox: roughly a third of mobile visitors in his market.

STEP 5: The CSS problem
The script inserted elements straight into the page. On four customer sites, the salon's own CSS made the form nearly unusable. On one, the submit button was invisible for six weeks before anyone reported it.

STEP 6: The key problem
Public keys had no domain restriction. A copy of one salon's snippet, pasted on an unrelated site, was creating bookings in their account.

STEP 7: The rebuild
A small versioned loader creating a sandboxed iframe with dynamic sizing, removing CSS conflicts entirely. State moved out of cookies into the URL and server-side sessions keyed by a token. Domain restrictions on public keys. Error reporting tagged by account and host page. Embed rebuild: 4 business days.

"It worked on every site I tested and failed for a third of real visitors. I had no way to know, because the failure happened on someone else's website in a browser I was not using." - Milan Novak

Have you tested your embed in Safari, on a site you don't control?

https://launchstudio.eu/en/blog/embedding-your-product-somewhere-else-widgets-and-iframes

#WebDev #SaaS #Embed #IndieHacker #LaunchStudio #Manifera
