Does your scheduling app store times safely? Tick what's true:

☐ Timestamps are stored in whatever time zone your development machine uses
☐ No explicit time zone offset is recorded
☐ All your testing happened between two clock changes
☐ Real appointments are already booked in the system
☐ You've never checked what happens on the night the clocks change

How many did you tick? Bram Kuijpers ticked all five.

Bram, a founder in Deventer, runs AfspraakPlan, an AI appointment scheduling tool for small service businesses, built entirely with Bolt. The first time the clocks changed for daylight saving after launch, several appointments booked before the transition showed at the wrong time afterward. The bug had been invisible through his entire development and testing period, which happened to fall within one consistent offset.

What LaunchStudio did, in 5 business days for €1,200:
✔ Existing timestamp data migrated to proper UTC-based storage
✔ Explicit conversion to local time only at display
✔ Future daylight saving transitions can no longer shift displayed times

By then it was real customer data that had to be migrated carefully, not a clean decision he could have made for free at the start.

"Everything I tested happened to fall within one consistent time period, so I never once noticed a problem. The very first clock change after real appointments were already booked is when things started displaying an hour off, and by then it was real customer data I had to carefully migrate rather than a clean decision I could have made for free at the very start." - Bram Kuijpers

What time zone are your timestamps really stored in?

https://launchstudio.eu/en/blog/choosing-timezone-default-ai-product-database

#AINativeFounder #LaunchStudio #Manifera #DatabaseDesign #ProductionReady
