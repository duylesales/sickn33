CASE FILE: The admin dashboard anyone could open

SUBJECT: DocuTrack, built by Tessa van Dijk, a solo technical founder in Nieuwegein, with Cursor. A document-approval workflow tool for small logistics and office-services firms in the region. She liked Cursor's control over the codebase and moved fast, but backend wasn't her specialisation.

INCIDENT: A beta user, testing with a colleague's account out of curiosity, navigated straight to the admin approval dashboard's URL. Nothing stopped them.

EVIDENCE:
- Authentication followed a pattern Cursor suggested: user roles were checked only in the frontend React components.
- No role check at the server level.
- API routes returned data without rejecting unauthorised requests first.

REMEDY (LaunchStudio, 5 business days, €1,000):
- Server-side role verification through middleware tied to the session.
- The relevant API routes rebuilt to reject unauthorised requests before they reach any data.
- Automated tests covering all three user roles in DocuTrack's workflow.
- Nothing else she had built was touched.

VERDICT: DocuTrack passed a follow-up security review from its first paying logistics client, and four Nieuwegein-area firms now use it.

STATEMENT: "Cursor gave me speed and control, but it doesn't know what a secure authorization pattern looks like unless I do. LaunchStudio filled that specific gap without touching anything else I'd built." - Tessa van Dijk

Where does your app actually check who's allowed in: the browser or the server?

https://launchstudio.eu/en/blog/ai-code-tool-nieuwegein

#AINativeFounder #LaunchStudio #Manifera #AICodeTool #Nieuwegein
