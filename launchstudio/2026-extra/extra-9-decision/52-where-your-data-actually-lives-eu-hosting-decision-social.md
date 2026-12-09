Femke Bosman answered the security questionnaire with total confidence. "Everything's in the EU."

Femke runs Ordly, a B2B procurement dashboard built on Bolt and hosted across Supabase and Vercel, serving mid-sized Dutch manufacturers. When a prospective enterprise customer's IT team asked exactly where data was processed, she knew the answer. She'd selected the Frankfurt region on her Supabase project at setup.

LaunchStudio was brought in to help answer the questionnaire accurately. The review found two things the Supabase dashboard could never have shown her.

First, Ordly's Vercel functions had no regions config set. Depending on where traffic came from, some request processing ran outside the EU.

Second, a Slack notification integration added months earlier was routing new-signup data, including company names and email addresses, through a US-based webhook relay. No DPA on file.

Neither gap was malicious. Neither was visible from the one place Femke had checked.

So the team pinned the Vercel functions to the EU edge region and replaced the Slack relay with a direct EU-region integration. Femke went back to the enterprise customer with a precise, tool-by-tool residency statement instead of a blanket claim.

The deal closed two weeks later.

"I thought 'EU region' was one setting I'd already handled. It turned out to be six settings, and I'd only actually checked one of them." - Femke Bosman

How many of your tools have you actually checked for where they process data?

https://launchstudio.eu/en/blog/where-your-data-actually-lives-eu-hosting-decision

#SaaS #EUHosting #LaunchStudio #Manifera #ScaleUp #GDPR
