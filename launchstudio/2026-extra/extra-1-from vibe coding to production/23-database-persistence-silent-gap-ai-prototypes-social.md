CASE FILE: Three weeks of client data, gone after a routine update

SUBJECT: VermogenOverzicht, built by Peter Jacobs, a former financial advisor in Alphen aan den Rijn, with Bolt. An AI tool helping small independent financial advisors track client portfolio summaries and generate periodic review reports. Peter had used it for several weeks with three real advisory clients' portfolio data while still adding features.

INCIDENT: After a routine feature update, Peter opened the app the next morning. Every client record from the previous three weeks was gone. The app looked and worked exactly the same. He first assumed it was a display bug.

EVIDENCE:
- Since its earliest version, VermogenOverzicht stored data in the application's in-memory state.
- It had never been migrated to genuine database storage as features were added.
- Every deployment restarted the process and erased everything that lived only in memory.
- This would have repeated, silently, with every future deployment.

REMEDY (LaunchStudio, 5 business days, €1,650):
- Migration to a properly configured PostgreSQL database.
- Automated daily backups.
- A verified restore process.

VERDICT: The data now survives deployments.

STATEMENT: "The app looked exactly the same before and after. Nothing about the interface ever suggested my data wasn't actually safe. It took losing three weeks of real client information to find out that 'it works when I refresh the page' meant almost nothing about whether it would survive an actual update." - Peter Jacobs

Where does your app actually keep its data between deployments?

https://launchstudio.eu/en/blog/database-persistence-silent-gap-ai-prototypes

#AINativeFounder #LaunchStudio #Manifera #VibeCoding #DataLoss
