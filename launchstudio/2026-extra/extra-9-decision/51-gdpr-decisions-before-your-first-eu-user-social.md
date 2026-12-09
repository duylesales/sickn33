From "I agree" checkbox to a deletion path that works. Huisly, stage by stage.

STAGE 1: The build
Tobias Verstappen built Huisly, a rental-viewing scheduling app for small Dutch property managers, entirely in Lovable over six weeks, with zero prior coding experience.

STAGE 2: The assumption
The signup flow had a single "I agree to the terms" checkbox. The database stored tenant phone numbers, viewing history and ID document uploads, with no distinction between what tenants had consented to share and what property managers were required to collect for the viewing itself.

STAGE 3: The review
Ahead of a wider rollout, Tobias approached LaunchStudio. The review found no working path to actually delete a tenant's data on request.

STAGE 4: The hidden corner
The ID uploads lived in a storage bucket the app never referenced again after upload, invisible to any deletion logic. And the single checkbox gave no record of what a tenant had agreed to versus simply been required to provide.

STAGE 5: The rebuild
The engineers rebuilt consent as separate, purpose-specific flags. They wired a real deletion path that reached the database, the storage bucket and the email provider together, and flagged which fields were genuinely necessary for the service versus added by default.

STAGE 6: The result
Huisly launched with a defensible, auditable consent record and a deletion process that worked end to end. When a property manager's own compliance team asked how tenant data was handled, Tobias could answer specifically and correctly.

"I thought I had 'done GDPR' because I had a checkbox. I had no idea the actual data was sitting in a corner of my storage bucket that nothing in my app could reach again." - Tobias Verstappen

If a user asked you to delete their data today, would it really disappear everywhere?

https://launchstudio.eu/en/blog/gdpr-decisions-before-your-first-eu-user

#AINativeFounder #GDPR #LaunchStudio #Manifera #EUStartups #FounderLife
