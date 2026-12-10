If your app broke tonight, tick what you'd have:

☐ A one-command rollback
☐ Error tracking that alerts your phone
☐ An external uptime check
☐ A restore you've actually rehearsed
☐ A pre-drafted message for customers

How many did you tick? For his first outage, Thijs Marsman had none.

Thijs runs Werkbon, a job-sheet and invoicing tool used by around seventy installation firms across Noord-Holland. On a Wednesday evening, a deployment broke the job-sheet screen. He found out from a customer's WhatsApp message ninety minutes in, then spent five hours in the editor hunting the bug while the app stayed down.

Afterwards, three business days built every box on the list:
✔ A deployment pipeline with staging and one-command rollback
✔ Error tracking wired to his phone
✔ An external uptime check alerting within two minutes
✔ A rehearsed restore, timed at 35 minutes
✔ A one-page runbook with a pre-drafted customer message

Four months later, a dependency update broke invoice generation. The uptime check didn't catch it, because the site was up. The error tracker did, eleven minutes after the deploy. He rolled back in under a minute, sent the pre-drafted message with two sentences changed, and diagnosed the cause the next morning with nothing at stake.

Twenty minutes of degraded service. One email. No complaints. He calls it "having a procedure instead of an adrenaline response". Pipeline with rollback, monitoring and alerting, rehearsed restore and runbook: €1,700.

"The first time, I spent five hours fixing something while it was broken for everyone. The second time, I spent one minute putting it back and fixed it properly the next day." - Thijs Marsman

How many of those five boxes could you tick today?

https://launchstudio.eu/en/blog/incident-response-for-solo-founders

#DevOps #IncidentResponse #Monitoring #Startups #LaunchStudio #Manifera
