A literature review tool that died on day one. MedLiterature, in numbers.

20 PDFs
What Dr. Lars van der Berg, a medical researcher in Leiden, could upload to MedLiterature, built with v0 and Cursor, to get a 10-page literature review with citations. On his MacBook, it was a miracle.

50 colleagues
Invited to the beta, after a one-click deployment to a standard Vercel account.

15 seconds
When every synthesis request died with a 504 Gateway Timeout. His code held a serverless request open for the 3 minutes Claude 3 Opus needed.

1 hardcoded key
His Anthropic API key, sitting in a configuration file.

4 hours
Until a web scraper found it and his account hit its $1,000 billing limit and was suspended.

30 minutes
The triage call where LaunchStudio found the problem: brilliant AI code, deployment architecture completely wrong for the workload.

3 changes
- Every API key revoked and secured with Doppler secrets management.
- The synchronous HTTP design replaced by an Upstash Redis queue: the frontend gets "Job Queued" instantly.
- A dedicated AWS background worker runs the synthesis, posting progress like "Reading PDF 3 of 20..." to a loading bar.

10 business days
To build it. €5,200 with the Launch & Grow Package plus Async Architecture Add-on.

300
Concurrent syntheses handled after relaunch, with no timeouts.

€1,200 a month
What university departments now pay for institutional access.

"I am a researcher, not a DevOps engineer. The code I built with AI was scientifically sound, but the cloud infrastructure crushed it instantly. LaunchStudio built the asynchronous deployment pipeline my app desperately needed. They made my prototype real." - Dr. Lars van der Berg

How long does your slowest AI task take, and how long will your host wait?

https://launchstudio.eu/en/blog/ai-deployment

#AIDeployment #DevOps #Serverless #TechStartups #SoftwareEngineering #LaunchStudio
