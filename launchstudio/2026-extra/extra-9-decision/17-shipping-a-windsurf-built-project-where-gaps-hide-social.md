A letter to the founder whose refactor "replaced" an old function

Dear founder,

When an AI tool refactors your code, check whether the old path is really gone. Nadia el Amrani found out what happens when it isn't.

Nadia, a founder in Tilburg, built Werkstroom with Windsurf over seven weeks: a compliance workflow tool for facility management companies, tracking inspections, certifications and expiry dates across client sites. Four companies were piloting it. A fifth, much larger, asked for a security summary before signing.

The review found it almost immediately. Two functions fetched a user's accessible sites:
- one written in week two, filtering by a siteIds array passed in by the caller,
- one generated in week five during a refactor meant to replace it, filtering by the user's organisation.

One dashboard component was still calling the old one, with an unfiltered list assembled client-side. With a modified request, any pilot user could retrieve inspection records for roughly eleven hundred sites belonging to the other three companies. The refactor commit had touched nine files. The tenth was the one that mattered.

The schema check failed too: three production columns no migration described, added by hand during a demo crunch.

LaunchStudio collapsed the duplicate paths into one organisation-scoped accessor, put all site access behind a single authorisation helper, reconciled the schema to a squashed baseline with migrations in the deploy step, and added a cross-tenant test to CI. Launch Ready: six working days, €3,200. Nadia sent the larger client a written findings-and-remediation document and closed the contract three weeks later.

"Both functions were fine. That's what I keep coming back to. Neither one was badly written - they just disagreed about one filter, and I'd have had to read both of them side by side to ever notice." - Nadia el Amrani

Check the tenth file,
The LaunchStudio team

P.S. Does your codebase have two functions that do the same job, with different filters?

https://launchstudio.eu/en/blog/shipping-a-windsurf-built-project-where-gaps-hide

#IndieHacker #AICoding #LaunchStudio #Manifera #ProductionReady #SaaS
