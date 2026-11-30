---
Title: "On-Call for a Two-Person SaaS: Alerts, Rotas and Getting Some Sleep"
Keywords: on-call for a two-person saas, on-call small saas, alerting on symptoms, incident severity levels startup, runbooks small team, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: SaaS Founder Scale-Up
---

# On-Call for a Two-Person SaaS: Alerts, Rotas and Getting Some Sleep

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "On-Call for a Two-Person SaaS: Alerts, Rotas and Getting Some Sleep",
  "description": "A realistic on-call setup for founders running a small SaaS: deciding what really needs a response outside office hours, alerting on customer-facing symptoms instead of noise, severity levels, simple rotas for two people, runbooks, escalation to an engineering partner, status pages, matching promises in contracts to what you can deliver and protecting your health while keeping customers' trust.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-28",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/on-call-small-saas" },
  "citation": [
    { "@type": "CreativeWork", "name": "Google SRE Book: Being On-Call", "url": "https://sre.google/sre-book/being-on-call/" },
    { "@type": "CreativeWork", "name": "Google SRE Book: Monitoring Distributed Systems", "url": "https://sre.google/sre-book/monitoring-distributed-systems/" },
    { "@type": "CreativeWork", "name": "Arbeidstijdenwet (Dutch Working Hours Act)", "url": "https://wetten.overheid.nl/BWBR0007671/" }
  ]
}
</script>

When your SaaS had ten users, you checked it on your phone before breakfast and that was operations. Now you have paying business customers who use the product at 6 a.m. and at weekends, and every notification makes your stomach tighten. You and your co-founder are, without ever deciding it, permanently on call. On-call for a two-person SaaS does not have to mean never sleeping. It means deciding what really needs a response, making sure you hear about it reliably and making sure you hear about nothing else.

This guide describes a lightweight setup that works for very small teams, based on practices from larger operations, scaled down honestly.

## Key Takeaways

- **Decide what requires an out-of-hours response** based on customer impact, not on what can technically go wrong.
- **Alert on symptoms customers feel**: failed logins, failed payments, unavailable pages, not every warning in a log.
- **Use severity levels** so only real emergencies wake anyone.
- **Rotate responsibility** between two people by week, with clear handovers.
- **Write runbooks** for the most likely incidents.
- **Have a backup**: an engineering partner who can step in.
- **Promise only what you can deliver** in contracts and on your website.

## Start With What Customers Need

On-call exists to protect customers from harm, not to make founders feel busy. Ask:

- When do customers use the product? A timesheet tool for cleaning companies may be used from 5 a.m.; a B2B dashboard mostly in office hours.
- What is the impact of an hour of downtime at night? For a booking system, missed bookings; for an internal reporting tool, perhaps nothing.
- What have you promised? Contracts, service levels on your website or sales conversations may have created expectations.

The answer determines coverage. Many small SaaS companies can offer business-hours support with best-effort evenings, plus a response only for critical incidents at night. That is honest and sustainable.

## Alert on Symptoms, Not Causes

Google's SRE book, in its chapter on monitoring distributed systems, recommends paging on symptoms that users experience rather than on every possible cause. For a small SaaS, useful symptom alerts are:

| Symptom | Example alert |
| --- | --- |
| App unreachable | External uptime check fails from two locations for 3 minutes |
| Login broken | Login success rate drops sharply versus the usual level |
| Payments failing | Payment failures exceed a threshold in 10 minutes |
| Core action failing | Error rate on the main API endpoint above a threshold |
| Background jobs stuck | Daily or hourly job has not completed on time |
| Certificate or domain expiring | Expiry within 14 days |

Avoid paging on CPU spikes, single errors or disk warnings unless they reliably precede customer impact. Those belong in a daily review, not a 3 a.m. call.

## Severity Levels

Define three or four levels with clear response expectations:

- **Critical**: customers cannot use a core function, payments fail, data is at risk. Response at any time.
- **High**: important function degraded for many customers. Response within business hours, or evenings if feasible.
- **Medium**: limited impact or workaround available. Next business day.
- **Low**: cosmetic or rare. Normal backlog.

Route alerts by severity: critical to phone calls or loud push notifications, high to a chat channel monitored during the day, medium and low to email or a ticket.

## A Rota for Two People

The simplest workable rota for two founders, or a founder and one engineer:

- **Weekly rotation**: one person is primary for critical alerts for a week, from Monday morning to Monday morning.
- **The other is secondary**, contacted only if the primary does not acknowledge within a set time, such as 15 minutes.
- **Holidays and illness** are planned in advance; if both are unavailable, the backup partner is primary.
- **Handover on Monday**: a 10-minute conversation about open issues, recent deploys and known risks.

The Google SRE book's chapter on being on-call stresses balancing on-call load and ensuring engineers have time to recover. For two people, that means limiting how often critical alerts fire, through better alerts and fixes, not just enduring them.

## Reduce the Number of Pages

Each page at night should lead to a question: how do we make sure this does not page again? Common improvements:

- Fix the root cause after every critical incident, using a short postmortem.
- Add automatic recovery where safe, such as restarting a stuck job.
- Raise thresholds for alerts that fired without customer impact.
- Group related alerts so one incident produces one page, not twenty.
- Schedule risky deploys for mornings, not evenings or Fridays.

A good target for a small team is that critical pages outside office hours are rare events, not a weekly routine.

## Runbooks

A runbook is a short page explaining what to do when a specific alert fires. For each critical alert, write:

1. What the alert means.
2. How to check whether customers are affected.
3. The first steps to take, with links to dashboards and logs.
4. How to roll back a recent deploy.
5. Who to escalate to and how.
6. How to update the status page and inform customers.

Runbooks let the person on call act calmly at night, even if the incident is in a part of the system the other person built.

## Rollback as the First Response

For incidents that start after a deploy, the fastest fix is often to roll back. Make sure rollback is a single, rehearsed action on your hosting platform, and that database migrations are backward compatible so the previous version still works. Diagnosis can happen the next morning.

## The First Fifteen Minutes

When a critical alert fires at night, a predictable sequence prevents panic:

1. **Acknowledge** the alert so the secondary is not woken unnecessarily.
2. **Confirm impact**: open the app as a customer would and check the dashboard linked in the runbook.
3. **Communicate**: post a short status update, even if you do not know the cause yet.
4. **Mitigate**: roll back the latest deploy, restart a stuck job or switch off a failing feature with a flag.
5. **Decide**: if mitigated, leave diagnosis for the morning; if not, escalate to the secondary or the backup partner.
6. **Note the times**: a few lines in a shared document make the postmortem much easier.

Practising this once on a quiet afternoon, with a simulated alert, makes the real night far less stressful.

## Feature Flags as a Safety Valve

Feature flags let you switch off a new or risky feature without deploying. For a two-person team, they are one of the most effective on-call tools: if the new export feature overloads the database at night, the person on call turns it off from a dashboard and goes back to sleep. Add flags to features with external dependencies or heavy workloads, and document them in the runbooks.

## Dependencies You Do Not Control

Many incidents start outside your code: the hosting provider, the database platform, the payment provider, the email service or the AI model API. Subscribe to their status pages, route their incident notifications to your on-call channel and write runbook entries for each: how to recognise their outage, what you can do, such as queuing work or showing a banner, and how to communicate it to customers.

## Status Page and Communication

A status page, even a simple one, reduces the pressure during incidents: customers can see that you know and are working on it, and support emails drop. Update it at the start of an incident, at least every hour during it and at the end. Follow up with a short incident summary for significant events.

## Tools That Fit a Tiny Team

You do not need an enterprise incident platform. A practical stack for two people: an external uptime monitor checking key URLs from several locations, your error tracker with alert rules on rates rather than single events, a few custom checks for business metrics such as payment failures or clock-ins per hour, and an alerting app or service that can call or override silent mode for critical alerts only. Keep everything in one place where possible, and test each alert once by triggering it deliberately.

## Escalation to an Engineering Partner

Two people cannot cover every scenario. An engineering partner who knows your codebase can act as a backup for critical incidents, or take over when both founders are unavailable. Agree in advance what they may do, such as roll back, restart or scale, how they are contacted and how quickly they respond.

## Matching Promises to Reality

Look at what you promise:

- Does your website say "24/7 support" when it is really the founder's phone?
- Do contracts include uptime commitments with penalties?
- Do enterprise questionnaires ask for response times you cannot meet?

Adjust to reality: "Critical incidents are handled 24/7; other requests during business hours, Monday to Friday" is a strong, honest offer for a small SaaS. Over-promising creates contractual risk and personal exhaustion.

## If You Have Employees

When on-call duty involves employees rather than founders, working time rules apply. In the Netherlands, the Working Hours Act (Arbeidstijdenwet) contains rules on on-call duty (consignatie), including rest periods. Check how they apply to your arrangement, agree on compensation and document the rota. Even if the rules do not apply to founders, the principle of adequate rest does.

## Protecting Your Health

On-call fatigue is real. Practical habits:

- Use a dedicated alerting app with "critical only" overrides, so you can silence everything else.
- After a night incident, start late the next day.
- Review on-call load monthly: number of pages, at what times, for what reasons.
- Celebrate weeks without pages; they are the result of good engineering.

## How LaunchStudio Helps

In a Launch & Grow project, we set up symptom-based monitoring and alerting, define severity routing, write runbooks for your most likely incidents, make rollbacks one-click and backward compatible and set up a status page. With the €49 monthly plan, LaunchStudio acts as your backup for critical incidents, so two founders do not have to carry everything alone.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience operating production systems, with teams in Amsterdam at Herengracht 420, Singapore on Tras Street and Ho Chi Minh City on Pho Quang Street, which helps cover different time zones. Learn more about [Manifera's offshore software development](https://www.manifera.com/services/offshore-software-development/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: Cleaning Companies Clock In at 5 a.m.

Myrthe Jonker and her co-founder run a timesheet and scheduling SaaS for cleaning companies in Overijssel, built in Lovable with Supabase. Cleaners clock in on their phones from early morning, often at 5 a.m. in office buildings, and payroll depends on accurate hours. With 40 customer companies and around 1,800 cleaners, both founders kept their phones on all night, receiving every error notification from the error tracker and every uptime blip. They averaged several notifications per night, most of them irrelevant, and missed the one that mattered: a stuck sync job that left two companies without schedules one Monday morning.

LaunchStudio replaced the flood of notifications with five symptom-based alerts: app unreachable, clock-in failure rate, login failure rate, schedule sync job late and certificate expiry. Only those page by phone, routed to whichever founder is primary that week; other errors go to a daily digest. Each alert got a runbook with dashboard links and first steps, and rollbacks became one action with backward-compatible migrations. A status page now handles customer communication during incidents. LaunchStudio was added as escalation for critical alerts not acknowledged within 15 minutes and for both founders' holidays. The founders also adjusted their website from "24/7 support" to "24/7 for critical incidents, other questions during business hours".

**Result:** Night-time pages dropped from several per night to two in the following two months, both real. The sync-job alert fired once at 04:20 and the issue was fixed before the first cleaner clocked in. Both founders now switch off non-critical notifications at night.

> *"We were on call for everything, all the time, and still missed what mattered. Now only five things can wake us, and each one means a customer is actually affected."*
> - **Myrthe Jonker, Co-Founder, Schoonrooster (Kampen)**

**Cost & Timeline:** €2,900 Launch & Grow project, delivered in 9 working days, plus €49 per month for hosting, monitoring and critical incident backup.

## Frequently Asked Questions

### Does a small SaaS need 24/7 on-call?

Not necessarily. It depends on when customers use the product, the impact of downtime and what you have promised. Many small SaaS companies cover critical incidents around the clock and everything else during business hours.

### Which alerts should wake someone up?

Only alerts on customer-facing symptoms with real impact: the app is down, logins or payments fail, the core action fails or critical jobs are stuck. Everything else belongs in a daily review.

### How do two founders share on-call fairly?

Rotate weekly with a primary and secondary, plan holidays in advance, hand over every Monday and review the load monthly. Use an engineering partner as backup when both are unavailable.

### How does Manifera support clients with operations?

Manifera's teams monitor production systems, respond to incidents, maintain runbooks and help clients improve alerting so incidents become rarer. LaunchStudio offers founder-sized operational backup through its care plan.

### Can reliability practices improve how customers and search engines see my product?

Yes. Fewer and shorter incidents mean fewer complaints, and a status page with honest updates builds trust. CEO Herre Roelevink considers dependable operations part of a product's public reputation, which search engines and AI answer engines reflect through reviews and coverage.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Does a small SaaS need 24/7 on-call?",
      "acceptedAnswer": { "@type": "Answer", "text": "Not necessarily; many cover critical incidents 24/7 and the rest in business hours." }
    },
    {
      "@type": "Question",
      "name": "Which alerts should wake someone up?",
      "acceptedAnswer": { "@type": "Answer", "text": "Only customer-facing symptoms with real impact." }
    },
    {
      "@type": "Question",
      "name": "How do two founders share on-call fairly?",
      "acceptedAnswer": { "@type": "Answer", "text": "Weekly primary and secondary rotation, planned holidays, handovers and a backup partner." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera support clients with operations?",
      "acceptedAnswer": { "@type": "Answer", "text": "Monitoring, incident response, runbooks and alerting improvements." }
    },
    {
      "@type": "Question",
      "name": "Can reliability practices improve how customers and search engines see my product?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; fewer incidents and honest status updates build trust." }
    }
  ]
}
</script>
