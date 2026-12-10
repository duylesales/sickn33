A function that trusted its caller vs one that checks. Declaratie, before and after.

Bram Osinga built Declaratie in Lovable, an expense-claim tool used by seven small accountancy practices around Hilversum. Employees submit claims; practice owners approve them. Approval ran in an edge function, the right architectural choice, because it needed a privileged key to write to a table employees couldn't modify. The function was well written, and did exactly what it was asked.

BEFORE ➜ AFTER

The function read user_id and role from the request body, and trusted both ➜ Identity derived from the verified session token, with the request body ignored for anything identity-related
Any employee could copy the approval request from the network tab, change two values, and approve their own claims at any amount ➜ Authorisation checked against the specific claim and practice
One unprotected function ➜ Caller verification added to all six functions in the project
Unchecked inputs ➜ Validation against shared schemas, unexpected fields rejected
A privileged key in functions that didn't need it ➜ Removed from two of them
No limits ➜ Rate limiting on submission and approval
Full claim contents in logs ➜ Metadata only, with contents logged on failure and deleted after seven days

Nobody had used it. The review found it first. And the practice owners' own accountant, who had asked how approval was controlled, got a written answer that satisfied the question. €2,300, completed in 5 business days.

"The function was on my server, so I thought it was safe. It never occurred to me that anyone could just call it themselves and tell it who they were." - Bram Osinga

Do your server functions take the user's identity from the session, or from the request?

https://launchstudio.eu/en/blog/supabase-security-edge-functions-and-boundaries

#Supabase #EdgeFunctions #Cybersecurity #Serverless #LaunchStudio #Manifera
