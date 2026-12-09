CASE FILE: Four hundred signups, no second visits

SUBJECT: Trainly, a session-planning tool for independent sports coaches, built in Bolt by Bram Oosterhuis.

SYMPTOM: A launch push brought 412 signups in three weeks. Second-session return rate: 6%.

INITIAL DIAGNOSIS: The onboarding flow. A rebuild was planned.

AUDIT, BEFORE THE REBUILD: Did the emails even arrive?

EVIDENCE:
- The welcome email went through a provider configured months earlier.
- SPF was present. DKIM had never been completed. No DMARC record at all.
- Delivery to Gmail, 71% of his signups, was landing in spam.
- Bram never noticed, because his own address was on a domain that accepted the mail.
- The sequence was purely scheduled, so the 6% who did return got a day-three email telling them to create their first session plan, which they'd already done.

REMEDY (email infrastructure audit, authentication setup and triggered sequence, delivered in 2 business days):
- Authentication completed for a dedicated sending subdomain.
- Transactional and onboarding streams separated.
- Day-one and day-three messages made conditional on whether a session plan existed.

VERDICT: Over the next six weeks, on comparable traffic, second-session return rate rose from 6% to 29%. The onboarding rebuild was never needed.

STATEMENT: "I was ready to rebuild the entire onboarding because of a DNS record I did not know I was missing. The emails were fine. Nobody was getting them." - Bram Oosterhuis

Have you checked whether your welcome email reaches a Gmail inbox, not spam?

https://launchstudio.eu/en/blog/the-welcome-emails-that-earn-a-second-visit

#SaaS #EmailMarketing #Onboarding #Deliverability #LaunchStudio #Manifera
