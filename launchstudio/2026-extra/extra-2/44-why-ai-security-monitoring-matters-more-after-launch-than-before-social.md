CASE FILE: The fix that quietly came undone

SUBJECT: PandBeheer, an AI-assisted property management SaaS built by Bart Scholten, a former real estate portfolio manager in Hengelo, with Cursor.

HISTORY: Months earlier, LaunchStudio had closed a multi-tenant data isolation gap affecting tenant-facing maintenance requests.

TRIGGER: A routine feature update added a bulk-export option for maintenance requests.

EVIDENCE:
- The new export was built without the ownership-check discipline applied in the original fix.
- It quietly reintroduced a version of the same isolation gap, specifically for the new feature.
- LaunchStudio's ongoing monitoring, part of Bart's continued Launch & Grow engagement, flagged the pattern within days of the update going live.
- No customer had reported or apparently even noticed anything wrong.

REMEDY:
- The new gap corrected within the same monitoring cycle that flagged it.
- The identical ownership-check discipline from the original fix applied to the export feature.
- Included in the existing €49/month Launch & Grow monitoring plan. Identified and corrected within 3 business days of the triggering update.

VERDICT: Regression closed before it had any measurable real-world impact.

STATEMENT: "If we hadn't already been on the ongoing plan, this could easily have sat there for months before anyone noticed, exactly the same way the original gap did before the first review. The monitoring caught what my own memory of 'we already fixed this' obviously couldn't." - Bart Scholten

What checks that your old fixes still hold after every new feature?

https://launchstudio.eu/en/blog/why-ai-security-monitoring-matters-more-after-launch-than-before

#SaaSFounder #LaunchStudio #Manifera #AISecure #ProductionReady
