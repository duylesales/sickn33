Ingrid's AI code review tool gave her codebase a clean report. No critical issues flagged.

Ingrid was building a contract-review tool for small law firms with Cursor. Confident in that result, she was preparing to onboard her first paying law-firm clients. Then a colleague suggested a second, human-led review, given how sensitive the legal documents were.

She brought the codebase to LaunchStudio for that review. The team didn't just read the code. They authenticated as two separate test law-firm accounts and tried to cross the line between them.

It worked. The scanner had marked the Row Level Security policy as present, and it was. But a subtle logic error in the policy's USING clause let one firm's session read another firm's uploaded contracts directly through the API. The automated scan had no way to catch it, because it only checked that the policy existed, not what it actually did.

The gap was closed and independently re-verified before any law firm's confidential documents were exposed. For her earliest clients, it avoided what could have been a serious professional-liability incident. €2,100 with the Launch Ready Package, 7 business days.

Automated scans are useful for what they can see. But "a policy exists" and "the policy protects the data" are different claims, and only testing it as two real accounts proves the second one.

Has anyone tested your access policies by logging in as two different customers?

https://launchstudio.eu/en/blog/launchstudio-vs-ai-code-review-tool

#LaunchStudio #Manifera #AISaaS #CodeReview #AppSec
