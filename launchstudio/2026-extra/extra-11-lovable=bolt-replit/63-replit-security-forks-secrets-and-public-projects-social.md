Public for an afternoon, forgotten for four months (dramatized, real facts)

JORIS: (months ago) Can you look at this bug? I'll make the project public for an afternoon.
FRIEND: Sure.
(He forgets to switch it back.)

Joris Veenstra built Routeplan on Replit, a delivery-route tool used by a courier company and two catering businesses around Leiden. The project files held a mapping API key, an email provider key and a database connection string, all added before he learned to use the secrets mechanism.

(Four months later.)

JORIS: This mapping invoice is about nine times the usual.
ENGINEER: Usage is coming from addresses on three continents.
JORIS: My customers are in Leiden.
ENGINEER: Your project's been public the whole time. With the keys in it.

Four business days of work:

ENGINEER: All three credentials revoked and reissued. The mapping key restricted by domain, with a hard monthly cap. Mapping calls behind a server-side endpoint that authenticates and rate-limits per account.
JORIS: And the rest?
ENGINEER: The email key into secrets, with the sending domain verified. The database string replaced. Project private. Six collaborators removed.
JORIS: Six? I only know two of them.
ENGINEER: And version history shows a fourth credential from your second week. Rotated. Spending limits on every metered service.

The provider credited part of the fraudulent usage once he showed the restriction and architectural change. Costs returned to normal within a week, and a deliberately empty public demo copy now exists for sharing. €1,750.

"I made it public for an afternoon so a friend could help me, and forgot. Four months later I was paying for other people's map lookups on three continents." - Joris Veenstra

Is any project of yours still public from the day you asked for help?

https://launchstudio.eu/en/blog/replit-security-forks-secrets-and-public-projects

#Replit #AppSecurity #APIKeys #VibeCoding #LaunchStudio #Manifera
