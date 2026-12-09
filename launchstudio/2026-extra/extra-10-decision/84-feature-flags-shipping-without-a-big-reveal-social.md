Three months of work reached all 90 accounts in one second. Taking it back took ninety minutes.

Lotte Vermeer runs Studiolijn, a client-project tool for design studios, built in Cursor. On a Monday morning, she deployed a redesigned project workspace to every account at once.

Within an hour, two problems appeared.

The new workspace loaded all project files at once instead of paginating. On her test account, with eleven projects, nobody would notice. For the four largest customers, it took 40 seconds.

And a permissions check had been missed on one panel. Studio members could now see budget figures previously restricted to owners.

There was no flag to switch it off. Both fixes needed emergency deployments. The permissions issue took 90 minutes to find and correct, and for all of that time, every account was exposed. Two customers noticed, and asked whether their financial data had been visible to freelancers on their team. It had.

Afterwards, Lotte added flag infrastructure: server-side evaluation, stable per account, with a database-backed switch. Significant changes now roll out to her first, then five volunteer studios, then 10%, then everyone, with a written stop condition at each step.

The next major change, a rebuilt file browser, surfaced a similar performance problem at the 10% stage. It affected three accounts for eleven minutes, instead of ninety. Feature flag infrastructure and rollout process: 2 business days.

"Three months of work reached everyone in one second, and it took ninety minutes to take back. The next one reached nine accounts, and I turned it off from my phone." - Lotte Vermeer

If your next release goes wrong, can you switch it off without a deploy?

https://launchstudio.eu/en/blog/feature-flags-shipping-without-a-big-reveal

#SaaS #IndieHacker #DevOps #FeatureFlags #LaunchStudio #Manifera
