One all-powerful key per customer vs scoped, revocable keys. Bouwdossier, before and after.

Merel Duijvestein built Bouwdossier with Lovable, construction document exchange for twelve building firms and four architectural practices around Almere: drawings, permits, inspection photos and contracts for about 300 active projects. Large customers wanted their project systems to push documents in automatically, so she built an API and issued each customer a key.

BEFORE ➜ AFTER

Keys stored in plain text, so she could show them to customers who lost them ➜ Keys hashed, shown once at creation, named per integration
Full access per key, including deletion and user management ➜ Separate read, write and admin scopes; nine of sixteen integrations needed only read-and-upload
No rate limit, never rotated ➜ Rate-limited, and all 16 keys revoked and reissued
One firm's key committed by a contractor eighteen months earlier to a repository later made public ➜ Access logs reviewed against the firm's records, showing no use from an unexpected origin
No customer control ➜ A settings screen where customers revoke their own keys and see last-used time and origin
Unsigned webhooks ➜ Outgoing webhooks signed, incoming ones verified and deduplicated
No attribution ➜ An integration audit trail tying every API action to a named key, plus one operation to revoke all of a customer's keys at once

The firm's IT manager reported the leak himself. Because logging went in before the answer was needed, Merel could show no unauthorised use, a point she now makes to prospects. The firm stayed and expanded its contract. €4,700, completed in 10 business days.

"A key I issued sat in a public repository for months with permission to delete every drawing on three hundred projects. It could have been read-only and nobody would have noticed the difference." - Merel Duijvestein

Does each API key you issue have only the access its integration needs?

https://launchstudio.eu/en/blog/ai-app-security-the-keys-you-hand-out-to-integrations

#APISecurity #Integrations #Lovable #ConTech #LaunchStudio #Manifera
