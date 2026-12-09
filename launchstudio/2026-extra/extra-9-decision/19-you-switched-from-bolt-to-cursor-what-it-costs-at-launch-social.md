Rittenboek: what switching from Bolt to Cursor left behind, in numbers.

1 weekend
Sem Vaandrager, a founder in Zwolle, built Rittenboek with Bolt: a mileage and expense logger for Dutch ZZP'ers, with automatic categorisation and a quarterly export for their accountant.

3 weeks later
He exported to a repo and continued in Cursor, adding multi-vehicle support, accountant sharing and Mollie subscriptions.

240 paying users at €7 a month
By January.

1 forgotten deployment
The original Netlify site was still building from a stale branch, still connected to the production Supabase project. Four months of code drift, live on a URL some early users had bookmarked.

2 Bolt-era RLS policies
Referencing a user_id column on a table since re-scoped to organisations. They matched nothing, so table behaviour depended on which client connected.

1 in 15 exports
Never arrived. The quarterly export, the feature accountants actually cared about, was started with an unawaited async call.

2 weeks
Sem spent on SPF and DKIM records, convinced it was an email problem.

4 fixes from LaunchStudio
1. Stale Netlify site removed.
2. Environment variables reconciled to a single committed .env.example.
3. RLS rewritten and verified against the current schema, with a squashed baseline migration.
4. The export moved onto a real queue with retries.

5 working days, €2,300
Launch Ready. No changes to the interface.

"The export bug was the funny one. I'd spent two weeks on SPF and DKIM records convinced it was email. The report was never being generated in the first place - the function had already returned." - Sem Vaandrager

What did your tool switch leave running that you've forgotten about?

https://launchstudio.eu/en/blog/you-switched-from-bolt-to-cursor-what-it-costs-at-launch

#IndieHacker #AICoding #LaunchStudio #Manifera #ProductionReady #StartupGrowth
