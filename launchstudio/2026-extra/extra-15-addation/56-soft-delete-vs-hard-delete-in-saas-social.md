Could one click in your app erase eighteen months of a customer's work?

Quick self-test. Tick every line that is true for your SaaS today:

☐ Every delete is a hard delete.
☐ Your schema uses on delete cascade everywhere.
☐ Deletions with large impact need no confirmation.
☐ There is no audit trail of who deleted what.
☐ Users have no way to undo a mistake.

How many did you tick? Pieter Kuiper, founder of Bouwplanner in Zwolle, could have ticked all five.

Bouwplanner is a planning tool for small construction and renovation companies, built with Bolt and Supabase. One morning, a project manager at a customer tried to remove a duplicate client record and deleted the real one. The cascade took four projects, over 600 tasks, around 1,200 photo references and every message with that client. Eighteen months of work, gone. Getting it back meant a point-in-time recovery to a copy and two days of manually reinserting records.

What LaunchStudio changed in 9 business days, for €3,300:
✔ Soft delete with deleted_at and deleted_by columns, hidden by Row Level Security
✔ One transaction that soft-deletes a client together with its related records
✔ Restrictive foreign keys instead of cascades, except for genuinely dependent data
✔ A trash view so admins restore items with their related data
✔ A confirmation summary, a ten-second undo button and an audit log
✔ A nightly purge of trash items older than 60 days

The result: in the following six months, users restored around 140 items themselves, without contacting support. No database restore since. And the customer who lost data became one of Pieter's references.

"A single click shouldn't be able to erase a year and a half of someone's work. Now it can't, and when people make mistakes, they fix them themselves." - Pieter Kuiper

If you ticked even one box, what would your customers lose tomorrow?

https://launchstudio.eu/en/blog/soft-delete-vs-hard-delete-in-saas

#SoftDelete #DataLoss #Supabase #ConstructionTech #AIFounder #LaunchStudio #Manifera
