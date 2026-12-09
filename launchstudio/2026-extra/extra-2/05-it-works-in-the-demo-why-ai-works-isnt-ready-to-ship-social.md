Picture an IT contractor at one of your partners, idly typing into your search box.

He isn't attacking anything. It's professional habit. He enters a deliberately malformed search string. And back comes a list of shipment records belonging to a completely different, unrelated customer account.

That happened to RouteWise, an AI-assisted logistics tracking app built with Lovable by Tim Oosterhuis, a former warehouse operations manager in The Hague. Dispatch teams use it to search shipment records by customer name or tracking number.

Tim had tested that search box constantly. Real customer names. Real tracking numbers. A hundred times. Never anything deliberately weird.

LaunchStudio's review confirmed what the contractor had stumbled on: the search feature passed raw user input directly into the database query, without sanitisation.

The fix replaced the vulnerable query construction with properly parameterised queries across every search and filter feature in the app. The search experience Tim's dispatch teams were used to didn't change. Input sanitisation and query hardening audit: 6 business days, €2,100.

"I tested that search box constantly while building it. I searched real customer names and real tracking numbers a hundred times. It never once occurred to me to type something deliberately weird into it." - Tim Oosterhuis

Have you ever typed something deliberately weird into your own search box?

https://launchstudio.eu/en/blog/it-works-in-the-demo-ai-works-isnt-ready-to-ship

#AINativeFounder #LaunchStudio #Manifera #AISecure #WebSecurity
