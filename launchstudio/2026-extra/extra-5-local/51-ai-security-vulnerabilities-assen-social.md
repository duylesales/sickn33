RaceGrid's road to the TT weekend, step by step.

STEP ONE: Six intense days
Bram Wolters built RaceGrid with Bolt: scheduling and telemetry sharing for support crews at the TT Circuit Assen weekend. Team managers assign pit slots, share sensor data and message crew members in real time. It looked ready.

STEP TWO: A sanity check
Three days before a trial rollout with two racing teams, Bram sent the link to a developer friend.

STEP THREE: The finding
Any logged-in user could open another team's telemetry feed by editing the team ID in the URL. The Supabase tables had no row-level security at all.

STEP FOUR: The fix
LaunchStudio's engineers audited the full database schema, added row-level security policies scoped to team membership, moved the Stripe secret key out of the frontend bundle into a server function, and added backend permission checks on every API route that had only been checked in the UI. 4 business days, €1,350.

STEP FIVE: The trial
The rollout went ahead on schedule, with both teams' data properly isolated. Zero data-isolation incidents during the TT weekend trial.

STEP SIX: The next season
RaceGrid signed a third team.

"I built RaceGrid to be fast, not to be a security project. I had no idea the way Bolt structured my database meant every team could see every other team's data. LaunchStudio found it and fixed it in less time than it took me to build the feature in the first place." - Bram Wolters

Who has sanity-checked your app before your first real users arrive?

https://launchstudio.eu/en/blog/ai-security-vulnerabilities-assen

#AINativeFounder #LaunchStudio #Manifera #AISecurityVulnerabilities #Assen
