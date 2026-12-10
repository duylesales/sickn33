Any user on Marijn Kuipers's platform could have made themselves an administrator. For four months, nobody tried.

Marijn built DierZorg in Lovable: a shared platform where independent veterinary practices around Apeldoorn manage appointments and patient records. Eleven clinics had signed up before the first security review.

Two findings mattered.

The user profile table held a role field, with a policy letting users update their own row. Add one field to a settings request, and you were an admin.

And every data policy checked only that the requester was authenticated and owned the record. Nothing checked which clinic the record belonged to. A vet at one practice could open another practice's patient records by changing a number in the address.

The second finding was the commercial one. DierZorg was mid-procurement with a nine-practice group, and their questionnaire asked exactly this.

Nine business days of work followed. Roles moved into a server-managed table, read-only for users, with every privileged operation verified server-side. An organisation condition went into every policy and every query, with the clinic identifier taken from the session, not the request. Sessions are invalidated on password change and on removal from a practice. And a test suite logs in as two users from different clinics and asserts neither can read the other's data.

Six weeks later, after a clean security review, the nine-practice group signed. The permission tests now run on every deploy. Launch Ready Package: €3,700.

"Any of my users could have promoted themselves to admin from the settings page. It had been live for four months and the only reason nothing happened is that nobody tried." - Marijn Kuipers

Can your users edit their own role through a settings request?

https://launchstudio.eu/en/blog/sessions-roles-and-admin-flags-in-ai-built-apps

#Supabase #Auth #Security #MultiTenancy #LaunchStudio #Manifera
