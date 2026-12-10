A letter to the founder who shared one password with every contractor

Dear founder,

Could you list everyone who can access your customers' data right now?

Nadine Peters built Kliniekagenda in Lovable, a scheduling tool used by eleven small private clinics around Breda, holding appointment records and patient contact details. Over two years she'd worked with four contractors: a designer, two developers and a marketing freelancer.

A clinic's privacy officer asked a routine question: who has access to patient data? She couldn't produce a list. Reconstructing it took a day and found:
- all four contractors still had access to something,
- two had the production database credentials, from one shared password manager entry,
- the marketing freelancer had full hosting access, for a landing-page task,
- the domain was registered in the first developer's personal account.

Six business days of work:
- individual accounts for everyone who genuinely needed one, and all shared credentials rotated,
- the domain transferred into her own account,
- a staging environment with generated data, so no future contractor needs production,
- read-only, time-limited production access as a logged exception path,
- role-based permissions where services supported them,
- processor agreements for the contractor still working with her,
- a written onboarding and offboarding checklist.

The clinic received a documented access list naming two people, and the privacy review passed. The offboarding checklist has since been used twice with nothing missed. €2,700.

"I hadn't given anyone access to patient data deliberately. I'd given four people one password because it was faster, and then never thought about it again." - Nadine Peters

One person, one account,
The LaunchStudio team

P.S. Whose personal account is your domain registered in?

https://launchstudio.eu/en/blog/giving-access-to-your-first-collaborator

#Security #AccessControl #Freelancers #DevOps #LaunchStudio #Manifera
