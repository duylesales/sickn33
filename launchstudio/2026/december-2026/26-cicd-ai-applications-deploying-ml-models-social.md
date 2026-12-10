One prompt edit, made on vibes. KwaliteitsCheck in numbers.

1 founder
Max Willems, a former quality inspector at a manufacturing plant in Roosendaal, who built KwaliteitsCheck with Cursor: AI that analyses uploaded product photos for manufacturing defects.

6 manufacturing clients
Served by the tool as it grew.

0 testing process
Max edited the defect-detection prompt himself whenever he wanted better accuracy, and deployed straight to production.

1 edit
Meant to make the AI more sensitive to a defect type one client said it was missing. Instead, it made the AI far more likely to flag normal manufacturing variation as a defect.

1 phone call
From a confused client, about a sudden spike in false-positive defect reports affecting their production-line decisions. That's how Max found out.

1 request
To LaunchStudio: not just fix this prompt, but stop it from happening again.

The safeguards
- A testing pipeline running every prompt change against a fixed set of known-good and known-defective reference images before deployment.
- Prompt version control, so every change is tracked and reviewable.
- Staged rollout, so a change reaches one client before all six.

€2,600 and 10 business days
For the AI-aware CI/CD pipeline.

4 months later
Two further prompt "improvements" had been caught by the reference-image suite before deployment. Previously, both would have reached all six clients undetected until they caused real production problems.

"I was basically deploying prompt changes on vibes. Now every change gets checked against real reference images before my clients ever see it. It's caught two mistakes I would have shipped straight to production." - Max Willems, KwaliteitsCheck

What checks a prompt change before your customers see it?

https://launchstudio.eu/en/blog/cicd-ai-applications-deploying-ml-models

#CICD #LaunchStudio #Manifera #AINativeFounder #DevOps #SaaS
