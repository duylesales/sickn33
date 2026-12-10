Stijn Groenewoud's admin page was protected by one thing: nobody knew the address. Then a browser remembered it.

Stijn built Aanmelder with Lovable, event registration for fourteen organisations around Zwolle: conference organisers, two municipalities and several trade associations. Around 60,000 registrations a year, including dietary needs, accessibility requirements and sometimes employer details.

The admin page sat at a path he considered unguessable. Access came from an is_admin column on the profile table. No two-factor authentication. One set of credentials shared between Stijn and a part-time colleague. And a button exporting every registration across all organisations as a spreadsheet, added once for a client who wanted their own data.

A freelance event coordinator borrowed a laptop the colleague had used. She typed the first letters of the site, and the admin path appeared from browser history. The session was still valid. She was looking at fourteen organisations' registration lists, recognised competitors' events, and called Stijn immediately.

Eight business days of work followed. Admin rights moved to a role users can't write, checked server-side on every admin endpoint. Two-factor enforced on admin accounts. The shared login split into three individual accounts, and two dormant ones removed, one belonging to a developer who'd left the year before. Shorter admin sessions, with re-authentication for sensitive actions. The global export replaced by a logged per-organisation export. Impersonation rebuilt as read-only, with a banner and a full record. An audit trail for every admin action. And four purpose-built support views covering what the panel was really used for. €3,900.

It was handled as a near-miss, with a written note to all fourteen organisations. All stayed.

"My admin page was protected by the fact that nobody knew the address. Then somebody's browser remembered it." - Stijn Groenewoud

Is your admin panel protected by a role, or by a secret address?

https://launchstudio.eu/en/blog/ai-app-security-admin-panels-and-the-access-nobody-audits

#AppSecurity #AdminAccess #Lovable #TwoFactor #LaunchStudio #Manifera
