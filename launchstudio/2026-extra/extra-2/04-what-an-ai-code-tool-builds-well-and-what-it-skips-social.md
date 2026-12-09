A login page in front of the admin panel isn't protection. PandBoard, before and after.

Lotte Janssen, a former estate agent in Groningen, built PandBoard with v0: an AI-assisted real estate listing tool with an internal admin panel for managing listings and agent accounts. A routine search-engine indexing check turned up the admin panel URL in Google's index, fully reachable without any login redirect.

BEFORE ➜ AFTER

A login form, bypassed by requesting the underlying page directly, granting full access ➜ Independent server-side role verification on every admin route
No server-side role check on admin routes at all ➜ Every admin request checked on the server
Admin URL sitting in Google's index ➜ Public reachability closed entirely, regardless of navigation links or search indexing
"It's behind a login" ➜ It's actually protected

Admin route access control audit: 7 business days, €1,900.

"I genuinely thought a login page in front of it meant it was protected. I had no idea the page behind the login was reachable directly the whole time." - Lotte Janssen

Have you tried opening your admin pages directly, without logging in?

https://launchstudio.eu/en/blog/what-an-ai-code-tool-builds-well-and-what-it-skips

#IndieHacker #LaunchStudio #Manifera #AISecure #VibeCoding
