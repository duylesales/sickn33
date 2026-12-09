Building in public, with a private problem. RuimteSchets, before and after.

Femke Dijkstra, a freelance interior designer turned founder in Assen, built RuimteSchets with Cursor: an AI tool that suggests room layouts and furniture from uploaded floor plans and style preferences. In her first week, following advice about building in public, she made the repository public. Later she brought it to LaunchStudio for a general pre-launch review, and the git history scan found something immediately.

BEFORE ➜ AFTER

A Google Maps API key hardcoded during an early session to add location lookup ➜ The exposed key rotated immediately
Later moved to an environment variable, so it felt "fixed" ➜ Recognised as still exposed in history
Still readable in three commits of a public repository ➜ Confirmed: no unauthorised usage, checked in the provider's usage logs
Anyone running the same scan could have found it ➜ Secret scanning in the CI pipeline
Nothing stopping it happening again ➜ Future hardcoded credentials caught and blocked before they reach a commit

3 business days. €650.

"I'd genuinely 'fixed' it in my head the moment I moved the key to an environment variable. I had no idea the old version was still sitting in three commits anyone could see in my public repo." - Femke Dijkstra

What's still sitting in your git history?

https://launchstudio.eu/en/blog/hardcoded-secrets-problem-nobody-notices

#AISecure #LaunchStudio #Manifera #IndieHacker #GitSecurity
