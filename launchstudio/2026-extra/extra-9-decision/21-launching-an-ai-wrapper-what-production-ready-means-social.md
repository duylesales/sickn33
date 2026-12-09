An AI wrapper losing money on its best customers, stage by stage.

STAGE 1: The product
Sander Vermeulen, a founder in Utrecht, built ClauseCheck with Cursor over a long autumn: a contract-review tool for Dutch SME law firms. Firms upload agreements, ClauseCheck flags unusual terms. At €89 per seat per month, early feedback was excellent.

STAGE 2: The bookkeeping
Three months in, gross margin was negative on the four largest accounts. Sander couldn't say why: every model call went through one function, with no attribution and no ceiling.

STAGE 3: The audit
Four findings in two days:
- the API key was reachable in the client bundle,
- every contract was sent whole, so a 60-page agreement cost forty times a 2-page one for a marginally better answer,
- no per-firm quotas, so one paralegal batch-processing an archive could saturate the rate limit for every other customer,
- uploaded documents flowed unfiltered into a prompt allowed to call an internal search tool, a clean prompt-injection path into other firms' data.

STAGE 4: The fix
A server-side proxy with per-firm quotas, chunked retrieval instead of whole-document prompts, a tool-permission check against the requesting user, and cost attribution written to every request row. Fixed price €4,400, live in nine business days.

STAGE 5: The new shape of the business
Cost per contract review fell by about 70% through chunking and model routing. The four unprofitable accounts became the four most profitable, and a usage meter turned overage into a second revenue line instead of a silent loss.

"I thought I was running a software company with a good margin. I was actually running a reselling operation with no meter on the pump. The fix took nine days and changed the shape of the business." - Sander Vermeulen

Do you know what each customer costs you in model calls?

https://launchstudio.eu/en/blog/launching-an-ai-wrapper-what-production-ready-means

#SaaS #AIWrapper #LaunchStudio #Manifera #ProductionReady #StartupGrowth
