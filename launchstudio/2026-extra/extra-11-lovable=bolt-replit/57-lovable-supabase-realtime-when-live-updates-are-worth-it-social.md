A letter to the founder whose app has live updates

Dear founder,

Your screen may show only the right data. Check what the live channel sends.

Youri Hendriks built Ritplanner in Lovable, a dispatch tool for six small courier companies around Eindhoven. Drivers see assigned jobs on their phones; dispatchers assign them from a desk. Live updates were the selling point, and they demoed beautifully.

In the first month:
- the realtime subscription on the jobs table had been enabled without authorisation,
- every connected driver received a notification for every job across all six companies, including competing couriers' customer addresses and prices,
- the app only displayed their own jobs, so nobody noticed, until a driver saw an unfamiliar address flash briefly on screen,
- drivers reported the board "going stale" on long shifts: subscriptions were never cleaned up, connections piled up until the limit, and nothing refetched after a tunnel or wifi handover.

Five business days of work:
- subscriptions respecting row level security with the company condition enforced, verified by connecting as drivers from two companies at once,
- subscriptions scoped to the driver's own jobs, not the whole table,
- cleanup on navigation, and a refetch on every reconnect,
- idempotent handling, so duplicate events don't duplicate rows,
- a visible connection indicator with manual refresh.

The cross-company exposure was closed before any complaint, the six companies got a written account, and stale-board reports stopped entirely. €2,550.

"The app showed each driver only their own jobs. The live channel was telling all of them about all of it, and the only reason we found out was a driver noticing an address blink." - Youri Hendriks

Check the channel, not just the screen,
The LaunchStudio team

P.S. Have you connected to your realtime feed as two different customers at once?

https://launchstudio.eu/en/blog/lovable-supabase-realtime-when-live-updates-are-worth-it

#Supabase #Realtime #WebSockets #Lovable #LaunchStudio #Manifera
