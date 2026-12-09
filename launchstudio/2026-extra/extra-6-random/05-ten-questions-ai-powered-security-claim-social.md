Fenna Aarden ran an "AI-powered security scan" before launch. It came back clean.

Fenna, a founder in Nijmegen, built ZorgMeld with Lovable: a care coordination app. Before launch, she signed up for a third-party tool advertising AI-powered security scanning, ran it, and got a green checkmark. Reassured, she moved ahead with her launch plan.

What the scan actually checked: hardcoded passwords and obviously exposed credentials in the source code. Useful, but a small slice of what security covers.

What it never touched: ZorgMeld's data layer. Care coordinators could access patient records from other coordinators' caseloads just by adjusting a request parameter. No authorisation check tied record access to a coordinator's actual assignment. The clean result had given her false confidence in exactly the area where the real risk was.

A colleague referred her to LaunchStudio for a second opinion before launch. Engineers ran a full authorisation audit alongside the credential checks, found the caseload-access gap, and implemented server-side authorisation tied to each coordinator's actual patient assignments. The kind of check that requires understanding the data model, not just scanning code for suspicious strings.

Full authorisation audit and caseload-access fix: 5 business days, €1,100.

"The scan gave me a green checkmark. It just didn't check the thing that actually mattered for a healthcare app." - Fenna Aarden

What did your last security scan actually check, and what did it skip?

https://launchstudio.eu/en/blog/ten-questions-ai-powered-security-claim

#AINativeFounder #LaunchStudio #Manifera #SecurityScanning #Authorization
