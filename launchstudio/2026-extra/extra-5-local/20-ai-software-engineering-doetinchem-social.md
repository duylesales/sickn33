Myths about "a basic technical review", from a Doetinchem manufacturing-tech founder.

Niels Terhorst built WerkVloer with Bolt for the region's manufacturing sector: shift scheduling and equipment maintenance logging for small industrial workshops. Two workshops in the Achterhoek had adopted it, and a larger manufacturing client was close to signing, pending what its operations manager called "a basic technical review". Niels asked LaunchStudio for an audit first.

MYTH: A maintenance log is just a list of entries.
FACT: For a manufacturing client, maintenance records serve compliance. WerkVloer's edits silently overwrote previous entries, with no history at all.

MYTH: Credentials for an integration are an internal detail.
FACT: The equipment API integration's credentials were exposed in the frontend.

MYTH: Separate workshop accounts keep data separate.
FACT: Shift-schedule data had no row-level security between workshop accounts.

MYTH: "Basic" means easy to pass.
FACT: One specific question about audit trails would have exposed all of it.

The fix, in 7 business days for €1,450: an append-only audit log for maintenance entries, API credentials moved to a secured backend layer, and proper workshop-level data isolation.

The result: WerkVloer passed the client's technical review and now runs across four workshops, with a full compliant maintenance audit trail.

"Their operations manager asked one specific question about audit trails, and I realized I had no idea if we even had one. The LaunchStudio review found that and two other issues I'd never have caught myself." - Niels Terhorst

If a client asked to see the history of a record in your app, could you show it?

https://launchstudio.eu/en/blog/ai-software-engineering-doetinchem

#AINativeFounder #LaunchStudio #Manifera #AIAudit #Doetinchem
