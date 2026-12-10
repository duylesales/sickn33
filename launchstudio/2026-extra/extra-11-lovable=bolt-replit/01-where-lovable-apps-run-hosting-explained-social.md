Sunday's launch email. Monday's busy twenty minutes. CourtSlot, stage by stage.

STAGE 1: The launch
Bram Verhoeven's app, CourtSlot, served three padel clubs around Rotterdam. On a Sunday evening he sent the Lovable preview link to the clubs' member mailing lists, roughly 900 people.

STAGE 2: Monday morning
About sixty of them tried to book a court in the same twenty-minute window.

STAGE 3: What broke
The frontend held. The database didn't: connections were opened per session and never pooled, so member thirty-one onwards saw a blank screen with no explanation.

STAGE 4: The phone chain
Two members called the club. The club called Bram. Bram had no logs to look at, because error tracking had never been set up.

STAGE 5: What else turned up
The Supabase project was running in a US region, and his booking API key was readable in the page source.

STAGE 6: The fix
Connection pooling and query fixes. The API key moved into a server-side function. The database migrated to an EU region, with a tested restore. Hosting moved to a proper deploy pipeline with a staging environment. Uptime and error monitoring wired to his phone. The Lovable frontend wasn't modified at all.

STAGE 7: Six weeks later
A 400-member release from a fourth club went through without incident. The one outage that did happen, a four-minute provider issue, reached Bram on his phone, not through a club manager. Launch Ready Package: live in 8 business days, €2,400, plus managed hosting at €49/month.

"I thought hosting was a box you tick. It turned out to be the difference between people booking a court and people phoning the club to complain about me." - Bram Verhoeven

What happens to your database when sixty people log in at once?

https://launchstudio.eu/en/blog/where-lovable-apps-run-hosting-explained

#Lovable #VibeCoding #WebHosting #Supabase #LaunchStudio #Manifera
