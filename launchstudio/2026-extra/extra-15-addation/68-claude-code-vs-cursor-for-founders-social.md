Two AI coding tools, one codebase, no rules. Here's how that played out for Laadplanner.

STEP 1: Lovable
Marieke Verbeek, a former logistics planner in Venlo, built Laadplanner in Lovable: a tool for small transport companies to plan loading slots at warehouses.

STEP 2: The split
The product outgrew Lovable. Marieke exported it to GitHub and switched to Cursor. The freelance developer she hired part-time preferred Claude Code.

STEP 3: The drift
Within two months, the codebase showed it. Cursor sessions put data access directly in components through the Supabase client. Claude Code sessions introduced server actions with Drizzle on a privileged connection, some queries scoped to the transport company, others not. Three error handling patterns. Partly hard-coded translations. A date library from each tool. No instructions for either, and pushes straight to a main branch that deployed automatically.

STEP 4: One architecture
LaunchStudio reviewed the codebase and agreed one design with Marieke and the freelancer: browser reads through the Supabase client protected by Row Level Security, writes through server actions using a scoped data access module. The unscoped queries were fixed, error handling, translations and dates consolidated, duplicate dependencies removed.

STEP 5: One set of rules
A shared instruction document, referenced from both Cursor rules and CLAUDE.md, covering architecture, security rules, conventions and protected paths. Plus branch protection, pull request reviews, automated tests including negative authorisation tests, and a staging environment. 10 business days, €3,700.

STEP 6: The next quarter
Both kept their preferred tools, but changes now followed the same patterns. The tests caught several AI-generated changes that would have bypassed tenant scoping. And Laadplanner signed its first warehouse operator, with over 200 transport company users.

"The argument about which tool was better turned out to be the wrong argument. What we needed was one set of rules both tools had to follow." - Marieke Verbeek

Do your AI tools follow the same rules?

https://launchstudio.eu/en/blog/claude-code-vs-cursor-for-founders

#ClaudeCode #Cursor #AICoding #Logistics #AIFounder #LaunchStudio #Manifera
