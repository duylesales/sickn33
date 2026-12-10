CASE FILE: A vendor risk assessment failed in under two hours

SUBJECT: Daniel Lim, a former underwriter in Singapore. Built CreditSense AI in Cursor: regional banks upload thousands of pages of applicant financial data and get an AI risk assessment in seconds. A pilot with a major Southeast Asian commercial bank.

AUDIT FINDINGS:
- Unredacted financial statements, with names, account numbers and national IDs, sent straight to OpenAI.
- No encryption at rest for uploaded PDFs.
- No audit trail, so the bank couldn't prove which underwriter generated which report.

VERDICT FROM THE CISO, in one sentence: "This architecture is a regulatory violation; the pilot is cancelled."

REMEDY (LaunchStudio, 14-day engineering sprint, €8,200, Launch & Grow Package with Enterprise Security & Compliance Add-on):
- Migration to AWS Singapore for data residency.
- AES-256 encryption at rest for every uploaded document.
- A DLP middleware pipeline on Microsoft Presidio, replacing names and account numbers with tokens like [PERSON_1] and [ACCT_1].
- Only tokenised documents sent to an Azure-hosted OpenAI instance with zero data retention enabled.

OUTCOME:
- The bank's re-audit passed with zero critical findings.
- The pilot converted into a €12,500-a-month enterprise contract.
- CreditSense AI is now SOC2 compliant and marketed to Tier 1 financial institutions.

STATEMENT: "I built a great tool, but I built a terrible security system. The bank's CISO looked at my code and saw a lawsuit waiting to happen. LaunchStudio didn't change what my app did; they changed how it protected data. They gave me the architecture I needed to actually sell to banks." - Daniel Lim

Could you prove to a bank which user generated which report?

https://launchstudio.eu/en/blog/ai-in-it-security

#ITSecurity #CyberSecurity #B2BSaaS #TechStartups #SOC2 #SoftwareEngineering #LaunchStudio
