The policy that returned everything (dramatized, real facts)

KOEN: (eighteen months ago) The members list comes back empty. Quick fix: let any authenticated user select from it.
(The list appears. He moves on.)

Koen Vermeulen built Ledenadmin with Lovable, membership administration for five sports clubs around Helmond. Roughly 4,000 members: names, addresses, dates of birth, direct-debit bank details, and in some cases medical notes relevant during training.

(Now. The tennis club's treasurer, who works in IT.)

TREASURER: How are the clubs separated from each other?
KOEN: Row level security is on.
TREASURER: And the policy says?
KOEN: (pause) Any logged-in user can read the members table.
TREASURER: So all 4,000 members can read every record, across all five clubs, with the public key in the page.
KOEN: Nobody has. But... yes.

Nine business days of work:
- each club made a tenant, with member, committee and administrator roles,
- policies rewritten per table and per operation, identity taken from the session,
- the role column moved out of the user-editable profile,
- bank details in a separate table only club administrators can read,
- indexes added after a policy-driven query slowed a list page,
- a one-page access model,
- testing from three accounts in different clubs plus an unauthenticated client, enumerating every table with the public key.

That last test found two unused tables, an old import staging copy of the member list and an audit table, both readable and both removed. The five clubs signed a joint data processing agreement that had been stalled. €4,600.

"Four thousand members could read each other's bank details because eighteen months ago a list came back empty and I made the error go away." - Koen Vermeulen

What did your quickest "make the error go away" fix actually allow?

https://launchstudio.eu/en/blog/supabase-security-row-level-security-policies-that-hold

#Supabase #RowLevelSecurity #Lovable #AVG #LaunchStudio #Manifera
