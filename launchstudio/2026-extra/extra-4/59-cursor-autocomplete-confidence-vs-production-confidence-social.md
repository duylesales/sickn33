Picture a user who is both a support agent and a department lead, opening a ticket they should be able to see. Access denied.

That happened in TicketVolg, an internal IT ticketing tool built with Cursor by Twan Buitenhuis, a technical solo founder in Coevorden.

While implementing access controls for viewing and resolving tickets, Cursor's autocomplete suggested a permission check. It looked correct and matched the surrounding code exactly. It passed Twan's read-through. It passed his manual testing too, which covered the role combinations he expected to matter: regular users, admins and support agents, each tested individually.

But the check was subtly wrong for one specific combination: someone holding both a support-agent role and a department-lead role at the same time. That combination didn't exist in Twan's test accounts. It did exist among his early users once TicketVolg was in real use.

LaunchStudio reviewed the whole permission system, not just the flagged check:
- the permission logic rewritten to evaluate combined roles correctly,
- a role-combination test matrix covering every realistic pairing of roles, not just roles tested one at a time,
- that matrix now runs on any future change to access control.

Permission system review, role-combination test matrix and access-control fix: 5 business days, €900. Every realistic role combination is now handled correctly.

"The code looked exactly as confident as everything else Cursor had suggested that week. There was nothing about it that said 'double-check this one.'" - Twan Buitenhuis

Have you tested users who hold more than one role at the same time?

https://launchstudio.eu/en/blog/cursor-autocomplete-confidence-vs-production-confidence

#AINativeFounder #LaunchStudio #Manifera #IndieHacker #CursorAI
