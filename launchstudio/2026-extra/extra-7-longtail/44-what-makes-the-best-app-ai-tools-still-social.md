CASE FILE: One law firm, another firm's documents

SUBJECT: DossierClair, built by Marc Dubois, a founder in Lyon. A legal document generation tool for small French law firms. Frontend and basic structure built with v0, chosen after comparing several AI app builders for its polished component output. The interface was clean and professional, exactly what a law firm would expect.

THE GAP: The document storage endpoint had no per-firm access control.

EVIDENCE:
- Any authenticated user could request another firm's stored documents by adjusting a request parameter.
- The frontend simply never showed the option. The backend never blocked it.
- For a tool handling confidential legal documents, a serious liability Marc hadn't known to test for.

REMEDY (LaunchStudio, 10 business days, €2,400):
- Server-side authorisation scoped to each firm's account on every document endpoint.
- Automated tests that deliberately attempt the same cross-firm access that previously succeeded, confirming it now fails.

LESSON: Hiding a button is not access control.

STATEMENT: "I'd compared four different AI tools on features and pricing. Nobody compared them on the one thing that actually mattered for a legal product - whether one client could see another client's files." - Marc Dubois

Has anyone tried to open another customer's files in your app, on purpose?

https://launchstudio.eu/en/blog/what-makes-the-best-app-ai-tools-still

#AINativeFounder #LaunchStudio #Manifera #DataSecurity #LegalTech
