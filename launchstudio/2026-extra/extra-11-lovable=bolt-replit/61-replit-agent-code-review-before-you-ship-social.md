A twenty-minute agent session, three weeks of fallout. Werkbriefje, step by step.

STEP 1: The request
Freek Wiersma built Werkbriefje on Replit, a job-sheet tool for four installation companies around Zutphen. He asked the agent to add PDF export for completed job sheets.

STEP 2: The delivery
About twenty minutes. It worked immediately. He shipped it without reading the change list.

STEP 3: Three weeks later
After a restart, the project wouldn't start.

STEP 4: What the session had really done
- Installed eleven packages, one pulling in a headless browser runtime that slowed start-up and sometimes broke the memory allowance.
- Added a second storage mechanism caching generated files beside the application, where a rebuild wiped them, so some job sheets could no longer be downloaded.
- Created an environment variable holding a library licence key, in a file committed to the project.

STEP 5: The fix
The PDF pipeline rebuilt with a lighter approach suited to the volume. Nine packages removed. Generated files moved to external object storage with per-company access. The committed key rotated and moved into proper secret storage. Memory back within the allowance.

STEP 6: The new routine
One request per session. Read the change list before accepting.

STEP 7: The result
Start-up time back to normal, and the missing job sheets regenerated from source data. Reading the change list takes Freek two minutes per session, and has caught two more unnecessary packages. €2,200, completed in 5 business days.

"It built the feature in twenty minutes and I was delighted. It also installed an entire browser to make a PDF and put a licence key in my repository, and I found out three weeks later." - Freek Wiersma

Do you read the change list before accepting an agent's work?

https://launchstudio.eu/en/blog/replit-agent-code-review-before-you-ship

#Replit #AIAgents #CodeReview #VibeCoding #LaunchStudio #Manifera
