A family asked Marloes Hendrickx to delete everything about their relative. Her app couldn't.

Marloes, a former social worker in Nijmegen, built ZorgNotities with Bolt: an AI tool that helps small home-care organisations manage client care notes and family communication. In its first year it grew to twelve care organisations and several hundred client records. Her focus had always been the core: notes and communication. GDPR's deletion requirements were never part of the design.

Then the request came, under the right to erasure.

Marloes discovered there was no clean way to fully remove one client. Care notes referenced client IDs across several related tables. Some data had been copied into a separate analytics summary table for organisational reporting. And backups kept full historical copies, with no straightforward way to purge one client's records from them.

LaunchStudio restructured ZorgNotities' data architecture to support genuine, complete deletion across every table and the backup retention policy. Because several hundred existing records had to be migrated into the new structure without disrupting the twelve organisations using the product every day, it became a real project: 12 business days, €3,400.

The requirement itself never changed. Only the cost of meeting it did, and the deciding factor was timing.

"If I'd asked for proper deletion handling when the database was empty, it would have been a small design decision. Asking for it after a year of real client data across a dozen organizations turned it into a genuine migration project. The requirement didn't change - my cost to meet it did, entirely because of when I addressed it." - Marloes Hendrickx

If a user asked you to delete everything about them today, could your app really do it?

https://launchstudio.eu/en/blog/gdpr-ready-from-day-one-compliance-vibe-coded-apps

#GDPR #LaunchStudio #Manifera #AINativeFounder #DataPrivacy
