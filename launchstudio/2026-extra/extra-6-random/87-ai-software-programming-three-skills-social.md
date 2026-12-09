Great at prompting and code review, missing the third skill. KustBeheer, before and after.

Milan Noordwijk, a founder in Noordwijk, built KustBeheer with Cursor: a coastal-property maintenance tool. He was genuinely skilled at prompting, getting clean, working output on the first try, and he reviewed every diff carefully, catching several real bugs along the way. By any reasonable measure, he was good at AI software programming. What he hadn't treated as its own skill was data architecture.

BEFORE ➜ AFTER

A data model built around one manager overseeing all properties, matching the first customer ➜ A proper many-to-many relationship between managers and properties
No AI session ever flagged the one-manager assumption ➜ The assumption redesigned out of the schema by LaunchStudio engineers
Every table, permission check and report assuming a single manager ➜ Existing single-manager data migrated into the new structure without downtime
A second customer wanting a second property manager, with no way to add one ➜ Multiple managers per account supported
"Adding a manager" that actually meant restructuring nearly every table ➜ The second customer onboarded the same week the fix shipped
Risk of breaking the first customer ➜ Confirmed: the existing customer saw no change in behaviour

Milan brought the problem to LaunchStudio instead of attempting it solo, since it was clearly outside the skill he'd built up. Data model redesign and migration: 5 business days, €1,800.

"I thought being good at prompting and code review meant I had this covered. I didn't know architecture was a separate muscle I hadn't built at all." - Milan Noordwijk

What assumption about your first customer is baked into your data model?

https://launchstudio.eu/en/blog/ai-software-programming-three-skills

#AINativeFounder #LaunchStudio #Manifera #DataArchitecture #AICoding
