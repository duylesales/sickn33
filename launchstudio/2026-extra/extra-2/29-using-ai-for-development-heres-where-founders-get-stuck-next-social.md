CASE FILE: The profile update that handed out admin access

SUBJECT: WerfMakelaar, an AI-assisted recruitment and staffing platform built by Lars Verbeek, a former staffing agency recruiter in Roosendaal, with Cursor. It distinguishes standard recruiter accounts from administrator accounts with broader platform access.

DISCOVERY: A partner testing the platform for Lars inspected requests out of technical curiosity.

EVIDENCE:
- The profile update endpoint accepted a role field alongside name and contact details.
- Submitting a request with the role set to "admin" actually changed the account's permission level.
- No server-side check prevented it.
- LaunchStudio's review confirmed the endpoint saved every field in the request, with no allow-list restriction.

REMEDY (LaunchStudio, mass assignment audit and allow-list implementation across update endpoints, 7 business days, €2,100):
- An explicit allow-list on every update endpoint in WerfMakelaar.
- Only intended fields can be modified through each form, whatever else a request contains.

VERDICT: Privilege-escalation risk closed platform-wide.

STATEMENT: "He showed me what he'd done and I genuinely didn't understand at first why it was even possible. It hadn't occurred to me that the same endpoint handling a phone number update could theoretically also hand out admin access." - Lars Verbeek

What else would your update endpoints save if someone added it to the request?

https://launchstudio.eu/en/blog/using-ai-for-development-heres-where-founders-get-stuck-next

#AINativeFounder #LaunchStudio #Manifera #AISecure #SoftwareEngineering
