A letter to the B2B founder whose first enterprise prospect is about to ask "Who sees what?"

Dear founder,

Your login works. But when an enterprise buyer asks who sees what, they're asking about authorisation, and that's a different problem.

Sophie de Wit, a founder in Rotterdam, spent four months building InzichtPro with Lovable: an analytics dashboard for Dutch retail chains. Every user had the same access to every dashboard, report and setting. Fine for small pilots. A deal-breaker for Blokker Netherlands, which wanted it across 40 stores with distinct access for store managers, regional directors and corporate analysts.

AI prototyping tools build authentication readily. Authorisation depends on each business's own structure, and no prototyping session produces it unprompted. InzichtPro had a front door with a lock. It didn't have rooms.

LaunchStudio implemented role-based access control without touching a line of her frontend:
- a roles table defining store_manager, regional_director, corporate_analyst and admin as data, not code,
- a user_roles table mapping each user to a role plus a scope (a store, a region, or nationwide),
- RLS policies on sales, inventory, foot_traffic and reports, filtering every query by role and scope at the database,
- a read-only ceiling for corporate analysts, however senior,
- an admin panel in her existing dashboard design, so the client's IT can manage users and roles themselves.

Launch Ready Package: live in 8 business days, €2,400. Blokker signed a pilot for 40 stores. When two more chains signed the next month, onboarding them meant inserting rows, not writing code.

"One enterprise prospect's question - 'who sees what?' - was worth more than all my small clients combined. LaunchStudio's answer was ready in 8 days. The contract was signed on day 10." - Sophie de Wit

Build the rooms, not just the door,
The LaunchStudio team

P.S. If your biggest prospect asked "who sees what?" tomorrow, what would you answer?

https://launchstudio.eu/en/blog/b2b-saas-role-based-access-control-case-study

#LaunchStudio #Manifera #RBAC #B2BSaaS #EnterpriseSales #Supabase #VibeCoding
