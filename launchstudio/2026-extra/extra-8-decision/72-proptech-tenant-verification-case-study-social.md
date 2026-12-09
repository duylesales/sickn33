A letter to the founder whose product needs sensitive documents

Dear founder,

The safest data is the data you never keep. Tom Bakker built a whole product around that idea.

Tom, a former property manager in Eindhoven who screened tenants manually for eight years, built HuurCheck with Lovable: a tenant screening tool that verifies identity and income before a lease signing, replacing tenants emailing payslips and ID copies. Landlords wanted it. The problem was data.

His prototype stored passport scans, payslips and employment contracts directly in Supabase Storage: a flat bucket with no encryption at rest, no automatic deletion, no access audit trail. The moment HuurCheck held those documents, it became a GDPR data processor, with impact assessments, 72-hour breach notification, access request handling and liability he couldn't meet.

So LaunchStudio redesigned the backend around data minimisation:
- tenants are redirected to a KYC provider's hosted flow, which handles upload and verification in its certified infrastructure; HuurCheck receives only the result,
- the database stores only the outcome, a timestamp, a reference ID and the provider's confidence score, so the landlord sees "Verified ✓" or "Not Yet Verified",
- results are deleted automatically 90 days after lease start (configurable), and tenants can request immediate deletion themselves,
- every verification event is logged with timestamps and anonymous identifiers, but no personal data.

Launch & Grow Package: live in 14 business days, €3,500. In its first three months, HuurCheck processed 187 verifications for 34 landlords across Eindhoven, Tilburg and Den Bosch, with zero sensitive documents stored on its infrastructure.

"I thought compliance meant hiring a lawyer and writing a 50-page privacy policy. Turns out the best compliance strategy is never having the data in the first place. LaunchStudio designed the system so I couldn't get in trouble even if I tried." - Tom Bakker

Keep the result, not the document,
The LaunchStudio team

P.S. Which sensitive files is your app storing that it only needs to verify?

https://launchstudio.eu/en/blog/proptech-tenant-verification-case-study

#LaunchStudio #Manifera #GDPR #DataMinimization #VibeCoding #PropTech #SaaSFounders
