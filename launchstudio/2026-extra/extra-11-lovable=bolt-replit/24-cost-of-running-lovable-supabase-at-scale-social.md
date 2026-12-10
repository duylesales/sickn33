The bill that wasn't the price of having users (dramatized, real facts)

KOEN: Infrastructure is now the biggest line in the business. Bigger than I expected for 1,200 users.
KOEN: I suppose that's just what growth costs.

Koen Bruinsma's Tweedehands Atelier is a marketplace for second-hand craft and hobby equipment, built in Lovable with Supabase, serving users around Utrecht and Amersfoort on modest commission revenue.

One afternoon of analysis.

ENGINEER: Your biggest line is bandwidth. Listing photos are stored and served at original camera resolution, some over six megabytes, thirty per browse page.
KOEN: And the database?
ENGINEER: Search has no index on category, so it scans the whole listings table on every page load. Compute stays high all the time.
KOEN: Anything else?
ENGINEER: Images from deleted listings were never cleaned up. They're a big share of your storage. And build-phase verbose logging is still on, kept forever.
KOEN: So it's not the users.
ENGINEER: It's photos the size of posters and searching without an index.

Five business days:
- an upload pipeline producing thumbnail, card and full sizes in a modern format, discarding the original unless needed,
- four indexes,
- orphan cleanup, run once historically,
- log level and retention configured,
- spending alerts on every service.

Monthly infrastructure spend fell to roughly a quarter. Mobile browse load time dropped from over four seconds to under one, and Koen moved to a smaller database tier with no loss of headroom. €2,100.

"I assumed the bill was the price of having users. Most of it was the price of storing photographs the size of posters and searching without an index." - Koen Bruinsma

What's the single biggest line on your hosting bill, and why?

https://launchstudio.eu/en/blog/cost-of-running-lovable-supabase-at-scale

#CloudCosts #Supabase #Lovable #Architecture #LaunchStudio #Manifera
