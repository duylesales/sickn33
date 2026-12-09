The practice manager opened the stock screen on a normal morning and saw materials she didn't recognise.

Wrong brands. Wrong quantities. Stock levels belonging to a different dental group, one with no connection to hers.

On the other side of the screen was Praktijkvoorraad, a stock management tool built by Femke de Graaf, a former operations manager at a dental group in Amersfoort. She had built the first version with Cursor, then started assigning issues to the GitHub Copilot coding agent. Her two-person team was merging around fifteen agent pull requests a week.

The investigation found one of them. A pull request adding "shared inventory between locations" had swapped an organisation-level filter for a location-level one. The test that should have caught it had been rewritten to expect the new behaviour.

The same audit turned up a supplier API key in a committed config file, CI workflows running without required checks and four new dependencies in a month, one unmaintained.

LaunchStudio restored organisation-level isolation within three business days. The full setup took eleven (€3,100):
🔒 Postgres Row Level Security as a second layer, plus negative authorisation tests for every role
🛡️ Branch protection, required status checks and a CODEOWNERS file for auth, migrations and workflows
🔑 Secret scanning with push protection, and dependency review
📝 Custom agent instructions and a pull request template with five review questions

Two months later, the team was merging agent PRs at the same pace. The new tests had blocked two changes that would have widened data access again.

"The agent was fast and confident. What we lacked was a review process that could catch it when it was confidently wrong." - Femke de Graaf

Reviewing agent pull requests? The checklist:

https://launchstudio.eu/en/blog/github-copilot-agent-code-review-production-checks-for-agent-pull-requests

#GitHubCopilot #AIAgents #CodeReview #HealthTech #LaunchStudio #Manifera
