A letter to the founder planning launch day

Dear founder,

On launch day, the exciting dashboard will look amazing. Watch the boring one too.

Bram Kooijman, a former restaurant operations manager in Den Haag, built Tafelplan: a shift-planning and table-forecasting tool for independent restaurants. He relaunched it on a new production setup after outgrowing his original no-code backend, with 130 restaurants on a waiting list and one shot at the announcement.

He ran the runbook:
- 09:12: his own test purchase worked, and the charge appeared correctly,
- the signup funnel looked healthy,
- 09:40: the email dashboard looked odd: 61 messages accepted, 61 delivered, but his own Gmail test had landed in the promotions tab, and the Outlook test hadn't arrived at all,
- bounce rate on outlook.com addresses: 100%.

The cause: the DMARC record on the sending subdomain had been added to staging DNS, but never to the production zone. Microsoft was rejecting outright. Google was demoting.

It was corrected in twenty minutes, and the forty-three affected confirmations were re-sent by hand before lunch. Without the runbook, Bram estimates he'd have found it around 15:00 through a support email, by which time roughly 200 signups would have been affected. Launch & Grow package, managed hosting, Stripe subscriptions, monitoring and launch-day support: live in 13 business days, €4,800.

"The number that saved me was on the boring dashboard. Everything on the exciting dashboard looked amazing while a third of my signups were being silently rejected." - Bram Kooijman

Watch the boring dashboard,
The LaunchStudio team

P.S. Have you sent a test signup to an Outlook address from production, not staging?

https://launchstudio.eu/en/blog/your-launch-day-runbook-first-six-hours

#SaaS #LaunchDay #LaunchStudio #Manifera #StartupGrowth #ScaleUp
