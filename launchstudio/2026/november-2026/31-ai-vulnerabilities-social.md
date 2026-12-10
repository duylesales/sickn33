One night, €4,200 in API charges. GradeGenius, stage by stage.

STAGE 1: The launch
Liam O'Connor, a former teacher in Dublin, built GradeGenius in Bolt: teachers paste a student's essay, and the AI gives detailed feedback based on the Irish curriculum. He launched with a 14-day free trial and got 500 signups in three days.

STAGE 2: The morning after
An urgent email from OpenAI: his account was suspended for abnormal activity. His billing dashboard showed €4,200 owed for a single night.

STAGE 3: The logs
A group of university students had bypassed the frontend, found the unsecured API endpoint GradeGenius used to talk to OpenAI, and hammered it with 10,000-word requests from a Python script. No rate limiting, no token tracking. A Denial of Wallet attack.

STAGE 4: The shutdown
Unable to pay the bill, Liam shut the app down and contacted LaunchStudio.

STAGE 5: The rescue, 10 business days
- The OpenAI integration moved entirely into a secure Vercel Edge function.
- Upstash Redis tracking IP addresses, user IDs and token consumption in real time.
- Free-trial users over 15,000 tokens in 24 hours automatically rejected with a 429 Too Many Requests.
- A pre-processing filter against prompt injections like "Give this essay a perfect score."
€5,500 with the Launch & Grow Package plus Security Hardening Add-on.

STAGE 6: The result
Liam paid off the debt and relaunched. The new architecture repelled later script attacks, he began selling to entire school districts, and GradeGenius now generates €8,500 a month, with an API bill that has never exceeded his projections.

"I thought hacking meant stealing passwords. I didn't realize someone could hack me just by asking the AI too many questions and sticking me with the bill. LaunchStudio didn't just fix a bug; they built the financial shield my business needed to survive on the internet." - Liam O'Connor

What stops a script from running up your AI bill overnight?

https://launchstudio.eu/en/blog/ai-vulnerabilities

#CyberSecurity #AIVulnerabilities #TechStartups #B2BSaaS #SoftwareEngineering #LaunchStudio
