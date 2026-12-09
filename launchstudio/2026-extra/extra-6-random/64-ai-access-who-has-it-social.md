CASE FILE: The test key nobody remembered to revoke

SUBJECT: DataToegang, a shared document tool for small nonprofits, built with Lovable by Lieve Prinsen, a founder in Wijchen.

BACKGROUND: During development, Lieve connected a third-party AI model provider through an integration key to test a document-summarisation feature. The feature later shipped in a different form, using a separate connection. The original test key was never revoked.

EVIDENCE:
- The key stayed active, unnoticed, in the project's settings.
- It had been scoped when the app held only sample documents.
- By the time real nonprofits were uploading real donor records and internal files, it still had standing access to whatever passed through the system.
- Nothing about running DataToegang day to day would ever surface it.

TRIGGER: A partner nonprofit asked, reasonably, exactly which third parties had access to their uploaded files. Lieve requested a security review.

REMEDY (LaunchStudio, integration access audit and key revocation, 3 business days, €650):
- The forgotten test key turned up within the first pass through the project's integrations.
- Key revoked permanently.
- Every remaining active connection mapped against its actual current purpose.
- A documented list Lieve can hand to future partners asking the same question.

VERDICT: DataToegang now has a fully documented, current list of every integration with access to customer data.

STATEMENT: "I had no idea that key even still existed. Nothing about the app running normally would have ever told me." - Lieve Prinsen

Which keys from your testing phase still have access to real customer data?

https://launchstudio.eu/en/blog/ai-access-who-has-it

#AINativeFounder #LaunchStudio #Manifera #AIAccess #DataSecurity
