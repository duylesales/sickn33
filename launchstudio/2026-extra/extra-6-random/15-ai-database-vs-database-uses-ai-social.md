An "AI database" with no backups. VoorraadSlim, before and after.

Casper Mulder, a founder in Rotterdam, built VoorraadSlim with Lovable: a small-business inventory tool he marketed as having "an AI database". Customers could type "how many blue mediums do we have left" and get an instant answer. Demos went well and early customers loved it. Ahead of a planned funding conversation, LaunchStudio ran a standard infrastructure audit.

BEFORE ➜ AFTER

The "AI" lived entirely in the query layer, a language model translating questions into SQL ➜ The chat interface, which worked, left completely untouched
Underneath: a standard Postgres database, auto-provisioned, with no backup strategy at all ➜ Automated daily backups
No snapshots, no point-in-time recovery, no replica ➜ Point-in-time recovery configured
No recovery plan if the host had a bad day ➜ Monitoring that alerts Casper before data loss, not after
Paying customers' inventory on one unprotected table ➜ Data that survives a server failure, a bad deploy or an accidental deletion

Backup configuration, point-in-time recovery setup and monitoring: 3 business days, €650.

"I thought 'AI database' meant the whole thing was smarter. Turns out the smart part was three lines of chat UI, and the dumb part - the actual data - was one bad night away from disappearing." - Casper Mulder

Behind your app's smart features, is the actual data backed up?

https://launchstudio.eu/en/blog/ai-database-vs-database-uses-ai

#AINativeFounder #LaunchStudio #Manifera #AIDatabase #DataBackup
