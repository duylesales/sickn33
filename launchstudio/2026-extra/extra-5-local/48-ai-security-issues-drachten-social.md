Could a regular user make themselves an admin in your app? Tick what's true:

☐ The browser sends the user's role along with requests.
☐ The server trusts that value instead of checking the database.
☐ Managers can see payroll-adjacent data for their teams.
☐ Nobody has tried editing a request to see what happens.
☐ There's no logging for privilege escalation attempts.

How many did you tick? Sietse Postma's ShiftHub ticked all five.

Sietse built ShiftHub with v0, moving fast on a tool his former employer had asked him to pilot: shift scheduling for manufacturing employers around Drachten. During a security review, LaunchStudio found that a user's role, employee or manager, was read straight from a value the browser sent. Any regular employee could edit a request and grant themselves manager-level access to their coworkers' shift and pay data.

What LaunchStudio did in 4 business days, for €740:
✔ The authorisation system rebuilt so every role check happens server-side
✔ Roles verified against account data, with no reliance on anything the client sends
✔ Logging that flags any future privilege escalation attempt

The result: the escalation path was closed before ShiftHub reached any live manufacturing client.

"I had no idea someone could just edit a request and become a manager in my own app. LaunchStudio found it before I signed my first real employer client." - Sietse Postma

Where does your app get a user's role from?

https://launchstudio.eu/en/blog/ai-security-issues-drachten

#AINativeFounder #LaunchStudio #Manifera #AISecurityIssues #Drachten
