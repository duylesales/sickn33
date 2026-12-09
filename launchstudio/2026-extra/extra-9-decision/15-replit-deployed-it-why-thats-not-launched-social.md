Deployed by Replit vs actually launched. Ploegrooster, before and after.

Timo Reijnders, an indie hacker in Groningen, built Ploegrooster with the Replit Agent: a shift-scheduling tool for hospitality teams. Eleven bars and restaurants paid €19 a month, and it had run without incident for two months. Then he asked the Agent to clean up some test rosters from development.

BEFORE ➜ AFTER

One database for both workspace and deployment ➜ Separate dev and production databases, with deployment-scoped secrets
The cleanup ran against the live database: about 340 published shifts gone on a Thursday afternoon ➜ Daily backups plus a tested restore
Free tier, no backups, no migration history: shifts rebuilt from customers' screenshots ➜ Drizzle migrations with a squashed baseline
NODE_ENV unset, so production served development stack traces ➜ Production configured as production
No rate limit on password reset ➜ Rate limiting on the auth routes
A shift-detail endpoint that never checked venue ownership, exposing other venues' staffing and hourly costs ➜ Per-venue ownership checks on all seventeen endpoints

The leaking endpoint had been live the entire time. Nobody had found it, which isn't the same as it being safe. LaunchStudio's Launch & Grow: seven working days, €2,750. Timo kept building in Replit afterwards.

"The data loss was survivable - embarrassing, but survivable. What actually kept me up was finding out the endpoint that leaked one venue's labour costs to another had been live the entire time. Nobody had found it. That's not the same as it being safe." - Timo Reijnders

Is your AI agent working on the same database your customers use?

https://launchstudio.eu/en/blog/replit-deployed-it-why-thats-not-launched

#IndieHacker #AICoding #LaunchStudio #Manifera #ProductionReady #StartupGrowth
