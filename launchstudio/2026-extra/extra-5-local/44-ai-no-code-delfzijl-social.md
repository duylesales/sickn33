CASE FILE: The upload box that accepted anything

SUBJECT: PortPulse, built by Jorn Wiersema with v0 and live in under two weeks. Scheduling and document sharing for small logistics suppliers working around the Delfzijl port. Suppliers upload shipping manifests and delivery confirmations straight into the app.

FINDING: A routine review flagged that the upload endpoint could technically accept executable files, not just the PDFs and images it was meant for.

EVIDENCE:
- Any file type accepted.
- Any file size accepted.
- No validation of any kind.
- Unnoticed until the review.

REMEDY (LaunchStudio, 3 business days, €590):
- Strict file-type validation.
- File size limits.
- Virus scanning on every upload.
- File storage moved to a properly isolated bucket, with access controls matching each supplier account.

VERDICT: PortPulse now safely handles daily document uploads from over a dozen local suppliers, with no exposure to malicious file uploads.

STATEMENT: "I didn't even know 'file upload validation' was something I needed to think about. LaunchStudio caught it before it became a real incident." - Jorn Wiersema

What would your upload box accept if someone tried?

https://launchstudio.eu/en/blog/ai-no-code-delfzijl

#AINativeFounder #LaunchStudio #Manifera #AINoCode #Delfzijl
