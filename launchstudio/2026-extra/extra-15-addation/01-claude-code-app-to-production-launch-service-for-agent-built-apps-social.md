🕒 Vrachtbod, from pilot to relaunch: a timeline

BEFORE: Joost Vermeulen spends fifteen years in freight forwarding in Venlo. He has never written production code, but he is comfortable in a terminal.

MONTHS 1-2: Over evenings, Claude Code builds Vrachtbod: a Next.js app with Postgres, a quoting flow, email notifications and a Mollie payment step. Shippers post loads, small transport companies submit price quotes.

PILOT: Six shippers and twenty carriers sign up. It goes well.

THE TIP: One carrier mentions, helpfully, that he can see competing bids by changing a number in the URL.

THE QUICK FIX: Joost asks Claude Code to fix it. The agent adds a check to the bid detail page. The API endpoint behind it, and two others, still return any bid to any logged-in user.

THE REVIEW: LaunchStudio also finds a Mollie API key in a committed seed script, tests that mock the database entirely and production deploys run from Joost's laptop.

DAYS 1-9:
• Ownership checks on all eleven endpoints that return business data
• Postgres Row Level Security as a second layer
• Leaked key rotated, git history cleaned
• Negative authorisation tests for every role
• Automated pipeline with staging, plus a CLAUDE.md with security conventions

DAY 9: Vrachtbod relaunches to the pilot group. €3,200, Launch Ready.

NEXT QUARTER: Around 2,300 quotes, no access incidents. Twice, the new tests block a deploy that would have reopened bid visibility.

"Claude Code built more than I could have imagined. What I needed was someone to tell me which of its decisions I could trust." - Joost Vermeulen

Shipping a Claude Code app to real users? Start here:

https://launchstudio.eu/en/blog/claude-code-app-to-production-launch-service-for-agent-built-apps

#ClaudeCode #AIAgents #Logistics #AIFounder #LaunchStudio #Manifera
