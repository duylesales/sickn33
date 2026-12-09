The customer's IT department had one request before Inkoopscan went live: a review.

Inkoopscan, built by Bart Scholten with Claude Code and Supabase, reads supplier invoices from email for small wholesalers, extracts lines and prices, and matches them with purchase orders. It worked. After months of agent sessions it also carried 214 direct and indirect dependencies.

So LaunchStudio examined every package added in the last quarter. Most were well known. Three were not.

The first had a name suggesting it parsed Dutch invoice formats. It had been published only weeks before it was added, with a single anonymous maintainer, no source repository and an install script that made a network request.
The second was abandoned, last updated years earlier, with known vulnerabilities.
The third duplicated an established library the project already used.

Worse: the lockfile wasn't committed, so every production build resolved versions freshly, and the CI environment where the agent ran had the production Supabase service role key.

Over 7 business days, for €2,800, the story changed. The suspicious and abandoned packages went. The invoice parsing helper was rewritten with the library already present. 37 unused dependencies were removed. The lockfile was committed and builds became reproducible. Because that install script had run in CI, every secret there was rotated and logs were checked: no unusual access. Dependency files became a protected path needing human review, supply chain scanning ran on pull requests, CI got separate limited credentials, and Claude Code's project instructions listed approved libraries.

The ending: Inkoopscan passed the IT review with a documented dependency policy and a software bill of materials. In the following months, the scanner flagged two more unfamiliar packages the agent suggested. Both were rejected before installation.

"I trusted every line the agent wrote because the app worked. I never thought about who had written the packages it was quietly installing." - Bart Scholten

Do you know who wrote the packages your agent installed last month?

https://launchstudio.eu/en/blog/hallucinated-packages-slopsquatting-in-ai-generated-code

#SupplyChainSecurity #ClaudeCode #AppSecurity #AIAgents #LaunchStudio #Manifera
