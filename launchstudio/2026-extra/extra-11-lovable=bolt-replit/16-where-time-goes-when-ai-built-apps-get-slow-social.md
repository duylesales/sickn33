The recipe page that got slower every week (dramatized, real facts)

USER: The browse page takes forever now.
ANOTHER USER: Five seconds. Sometimes nine.
FENNA: Maybe I need a bigger database plan.

Fenna Hoekman's Kookstudio hosts recipes and meal plans for a community of home cooks around Zwolle. It launched fast and grew steadily. By month five, her most active users were complaining.

One hour of measuring.

ENGINEER: Your browse page makes one query for recipes. Then one per recipe for its author. Then one per recipe for its tags.
FENNA: How many in total?
ENGINEER: 121 requests for a page of forty recipes.
FENNA: Oh.
ENGINEER: The recipes table has no index on category, so every filtered view reads all 4,300 rows. And photos are served at full upload resolution: 3.8 megabytes each on average, forty per page.
FENNA: So, not a bigger plan.
ENGINEER: Four indexes and smaller photos.

Five business days:
- three queries collapsed into one nested select,
- four indexes on the columns actually used for filtering and sorting,
- an upload pipeline generating thumbnail, card and full sizes in a modern format,
- the bundle split, so the browse page no longer downloads the recipe editor's dependencies.

The browse page went from five-to-nine seconds to under one second on a mid-range phone over mobile data. The monthly storage and bandwidth bill fell by roughly two-thirds as a side effect. €2,200.

"I had been reading about upgrading my database plan. The actual problem was four missing indexes and photographs the size of posters." - Fenna Hoekman

How many requests does your slowest page actually make?

https://launchstudio.eu/en/blog/where-time-goes-when-ai-built-apps-get-slow

#Performance #Supabase #Lovable #DatabaseOptimization #LaunchStudio #Manifera
