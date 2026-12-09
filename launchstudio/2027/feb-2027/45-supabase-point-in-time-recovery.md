---
Title: "Supabase Point-in-Time Recovery: When Daily Backups Are Not Enough"
Keywords: supabase point-in-time recovery, supabase pitr, supabase backups, postgres wal recovery, database herstel supabase, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# Supabase Point-in-Time Recovery: When Daily Backups Are Not Enough

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Supabase Point-in-Time Recovery: When Daily Backups Are Not Enough",
  "description": "A practical guide to Supabase point-in-time recovery for founders of AI-built apps: how daily backups and PITR differ, what recovery point and recovery time objectives mean, what is not included in database backups, how to rehearse a restore, how to recover from a bad migration or an AI-generated delete query and when PITR is worth its cost.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-21",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/supabase-point-in-time-recovery" },
  "citation": [
    { "@type": "CreativeWork", "name": "Supabase Docs: Database Backups", "url": "https://supabase.com/docs/guides/platform/backups" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Point-in-Time Recovery Usage", "url": "https://supabase.com/docs/guides/platform/manage-your-usage/point-in-time-recovery" },
    { "@type": "CreativeWork", "name": "PostgreSQL Docs: Continuous Archiving and Point-in-Time Recovery", "url": "https://www.postgresql.org/docs/current/continuous-archiving.html" },
    { "@type": "CreativeWork", "name": "AWS Well-Architected: Disaster Recovery Objectives", "url": "https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/disaster-recovery-dr-objectives.html" },
    { "@type": "CreativeWork", "name": "NIST SP 800-34 Rev. 1: Contingency Planning Guide", "url": "https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final" }
  ]
}
</script>

Supabase point-in-time recovery is a feature most founders only look up after something has gone wrong. An AI coding agent runs a migration that drops a column. A "cleanup" script generated in a hurry deletes rows from the wrong table. A customer's admin bulk-deletes records by mistake at 15:40 on a Thursday. With daily backups, your best option is to go back to last night's snapshot and lose everything that happened since. With point-in-time recovery, you can restore the database to 15:39.

This guide explains how Supabase backups and point-in-time recovery work, what they do and do not cover, how to decide whether you need PITR, how to rehearse a restore and how to prevent the incidents that make you need it. It focuses on practical decisions for small SaaS teams.

## Key Takeaways

- **Daily backups restore to a snapshot**, typically from the previous day, so you can lose up to a day of data.
- **Point-in-time recovery restores to a specific moment**, using continuous archiving of the PostgreSQL write-ahead log.
- **PITR is a paid add-on** on Supabase with compute and plan requirements; check the current pricing and usage documentation.
- **Database backups do not include the files** in Storage buckets; plan for those separately.
- **A restore affects the whole database**, so practise it before you need it.
- **Prevention matters as much as recovery**: review migrations, restrict destructive scripts and test against staging.

## How Supabase Backups Work

According to Supabase's backup documentation, projects on paid plans get daily backups, with retention depending on the plan. You can restore a project to one of these daily backups from the dashboard. A restore replaces the current database state with the backup, which means any data written after the backup is lost unless you export it first.

This is fine for disasters where losing a day of data is acceptable. It is not fine for a SaaS where customers create invoices, bookings or records throughout the day.

## How Point-in-Time Recovery Works

PostgreSQL writes every change to a write-ahead log (WAL) before applying it. PostgreSQL's documentation on continuous archiving and point-in-time recovery explains the principle: by combining a base backup with archived WAL files, you can replay changes up to any moment. Supabase offers this as a managed add-on. When enabled, WAL is archived frequently, and you can choose a precise timestamp to restore to within the retention window.

| Aspect | Daily backups | Point-in-time recovery |
| --- | --- | --- |
| Restore target | A daily snapshot | Any moment within the retention window |
| Maximum data loss | Up to about a day | Typically a few minutes |
| Cost | Included in paid plans | Paid add-on, with compute requirements |
| Retention | Depends on plan | Choice of retention period |
| Use case | Total loss, simple apps | Mistakes during the day, data-heavy apps |

The Supabase PITR usage page describes billing and retention options. Pricing changes over time, so check it before deciding.

## RPO and RTO in Plain Language

Two terms help you decide what you need, as described in the AWS Well-Architected guidance on disaster recovery objectives:

- **Recovery point objective (RPO)**: how much data you can afford to lose, measured in time. With daily backups, your RPO is up to 24 hours. With PITR, it is minutes.
- **Recovery time objective (RTO)**: how long you can afford to be down while restoring.

Ask yourself: if the database had to be restored right now, how much lost data would customers tolerate? For a booking system, losing a day of bookings means double bookings and angry customers. For a content site that changes weekly, a day might be acceptable.

## What Is Not in Your Database Backup

Founders often assume "backup" means everything. It does not:

| Component | In database backup? | What to do |
| --- | --- | --- |
| Tables, rows, functions, RLS policies | Yes | Covered |
| Auth users | Yes, in the auth schema | Covered |
| Storage object metadata | Yes | Covered |
| Files in Storage buckets | No | Separate backup or replication strategy |
| Edge Function code | No | Keep in Git |
| Project settings, secrets, environment variables | No | Document and store securely |
| Data at third-party services (Stripe, email) | No | Relies on those providers |

Supabase's backup documentation notes that the actual files in Storage are not part of the database backups. If losing uploaded files would hurt, copy them regularly to separate storage, for example with a scheduled job that syncs buckets to an S3-compatible service.

## When Is PITR Worth It?

PITR is worth it when:

- Customers create or change important data throughout the day.
- Losing several hours of data would cause financial or legal problems.
- Several people, or AI agents, run migrations and scripts against production.
- Enterprise customers ask about your RPO in security questionnaires.

It is less necessary when:

- The app is pre-launch or in early beta with test data.
- Data changes rarely and can be reconstructed.
- You have a separate, frequent export of the critical tables.

## Rehearsing a Restore

A backup you have never restored is a hope, not a plan. Rehearse:

1. **Choose a scenario**, such as "a migration dropped the orders table at 14:00".
2. **Restore to a new project** or a staging environment where possible, rather than overwriting production during a drill.
3. **Measure the time**, from decision to working app, including reconnecting environment variables.
4. **Verify data**: check row counts and recent records.
5. **Document the steps** in a runbook: who decides, how to communicate with customers, how to reconcile data written after the incident.

Rehearsals reveal surprises, such as restore times longer than expected or missing secrets.

## Recovering From a Bad Migration

When something goes wrong, the full restore is not always the best option, because it rolls back everything, including legitimate changes made after the incident. Alternatives:

- **Targeted recovery**: restore to a separate project at the moment before the incident, then copy only the affected rows or table back into production.
- **Reverse migration**: if the migration is reversible and data was not deleted, write a fix migration.
- **Full restore**: when the damage is widespread and recent data is limited.

Targeted recovery is often the best compromise for a busy SaaS, but it requires care with foreign keys and IDs.

## Preventing the Incidents

Most data loss incidents in AI-built apps come from a handful of causes:

- **AI agents with production access**: an agent connected to the production database through an MCP server or CLI runs destructive commands. Give agents access to development or staging projects, not production.
- **Migrations without review**: AI-generated migrations with DROP or ALTER statements applied directly. Review every migration and apply them through a pipeline.
- **Scripts with broad DELETE or UPDATE statements**: always run them first in a transaction with a SELECT to see what will change.
- **Missing RLS**: a user or bug deletes other customers' data because policies were missing.
- **No staging environment**: changes are tested on production.

## Building a Simple Runbook

Write a one-page runbook and store it where you can find it during an incident:

| Section | Content |
| --- | --- |
| Triggers | When to consider a restore |
| Decision maker | Who decides, with a backup person |
| Steps | Dashboard steps for daily restore and PITR |
| Storage | How to restore files |
| Secrets | Where environment variables are documented |
| Communication | Template messages for customers |
| Reconciliation | How to recover data written after the incident |
| Contacts | Supabase support, key partners |

NIST's contingency planning guide, SP 800-34, is written for larger organisations, but its structure is a useful checklist even for small teams.

## Monitoring and Early Detection

The sooner you notice a problem, the less data you lose and the simpler recovery is. Practical measures:

- **Row count alerts** on critical tables: a sudden drop in the number of orders or bookings triggers a notification.
- **Audit logs** for destructive admin actions, recording who deleted what and when.
- **Error monitoring** that catches a spike in failed queries after a deployment.
- **Migration logs** in your deployment pipeline, so you know exactly when a schema change was applied.

Knowing the exact time of an incident is essential for PITR: you need to choose a moment just before the damage. Logs with precise timestamps make that choice much easier.

## Communicating With Customers After a Restore

A restore affects customers, especially if some of their recent work is lost or needs to be re-entered. Be honest and specific: what happened, what time range is affected, what you restored and what customers may need to check or redo. Offer help with reconciliation for affected accounts. Customers generally forgive incidents that are handled transparently, but not ones they discover themselves.

## Exports as an Extra Safety Net

Even with PITR, an independent copy of your data outside Supabase adds protection against scenarios such as account lockout, billing problems or accidental project deletion. A simple approach is a scheduled job that runs pg_dump against the database, encrypts the output and stores it in separate cloud storage with its own access controls and retention. Keep a few weekly copies and test that a dump can actually be restored into a fresh PostgreSQL instance. This takes an afternoon to set up and gives you a recovery option that does not depend on a single provider.

Be careful with what you export. Database dumps contain personal data, so treat them with the same security as production: encryption, restricted access, a defined retention period and a mention in your records of processing activities.

## Questions Enterprise Customers Ask

Larger customers increasingly include backup and recovery questions in security questionnaires. Typical questions:

| Question | What a good answer includes |
| --- | --- |
| How often is data backed up? | Daily backups plus continuous archiving if PITR is enabled |
| What is your RPO and RTO? | Concrete numbers based on your setup and restore drills |
| Where are backups stored? | Region and provider, ideally within the EU |
| Are backups encrypted? | Yes, with provider-managed encryption |
| When did you last test a restore? | A date and the result of the drill |
| Are uploaded files backed up? | Yes, with a description of the separate process |

Being able to answer these quickly and truthfully shortens sales cycles.

## Common Mistakes

- Assuming the free or default plan includes the backups you need.
- Never testing a restore.
- Forgetting that Storage files are not in database backups.
- Letting AI agents run commands against production.
- Restoring production immediately and losing legitimate recent data.
- No documentation of environment variables and secrets.

## How LaunchStudio Helps

In a Launch Ready project, we assess your data risks, recommend a backup strategy with or without PITR, set up Storage file backups, separate staging from production, introduce migration review and a deployment pipeline, write a restore runbook and rehearse a restore with you.

LaunchStudio is backed by Manifera's 120+ engineers, who run production databases for European SaaS companies. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. See [Manifera's web app development services](https://www.manifera.com/services/web-app-develop/) or [use the LaunchStudio calculator](https://launchstudio.eu/#calculator).

## Real example

### An AI-Native Founder in Action: The Afternoon a Migration Deleted Orders

Nadia Benali runs a B2B ordering platform for independent bakeries, built in Bolt and Cursor with Supabase. Wholesale customers place orders throughout the day. One afternoon, she asked her AI agent to "clean up the old order status columns". The agent wrote and applied a migration directly to production that dropped a column and, through a cascade, deleted order lines linked to a renamed status table. She discovered it when bakeries called about missing orders.

Her project had daily backups only. Restoring last night's backup would have erased a full day of new orders and customer changes. LaunchStudio helped her recover by restoring the backup to a separate project, reconstructing the deleted order lines from the backup and from order confirmation emails, and carefully importing them back.

Afterwards, the team enabled point-in-time recovery, created a staging project, removed the AI agent's access to production, moved migrations into a reviewed GitHub workflow, added a nightly sync of Storage files and wrote a restore runbook. A restore drill showed a full PITR recovery to a new project in under 40 minutes.

**Result:** When a customer's employee bulk-deleted product prices three months later, Nadia restored the affected table from a point two minutes before the mistake, with no other data lost.

> *"The first incident cost me two stressful days. The second one cost me twenty minutes, because I had prepared."*
> - **Nadia Benali, Founder, BakkersBestel (Utrecht)**

**Cost & Timeline:** €2,600 Launch Ready project including recovery support, completed in 7 working days.

## Frequently Asked Questions

### What is the difference between Supabase backups and PITR?

Daily backups restore to a snapshot from a specific day. Point-in-time recovery uses archived write-ahead logs to restore to any moment within the retention window, usually losing only minutes of data.

### Are Storage files included in Supabase backups?

No. Database backups include storage metadata, but not the actual files in buckets. Back up important files separately.

### When should I enable point-in-time recovery?

When customers change important data throughout the day, when losing hours of data would cause serious problems or when several people or AI agents change production.

### Can Manifera help set up backups and recovery?

Yes. Manifera's engineers design backup strategies, staging environments, migration pipelines and restore runbooks. LaunchStudio offers this to founders of AI-built apps.

### Does reliability affect AI search visibility?

Indirectly. CEO Herre Roelevink notes that reliable products earn better reviews and fewer complaints, and that reputation shapes how AI assistants describe and recommend them.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is the difference between Supabase backups and PITR?",
      "acceptedAnswer": { "@type": "Answer", "text": "Daily backups restore snapshots; PITR restores to any moment." }
    },
    {
      "@type": "Question",
      "name": "Are Storage files included in Supabase backups?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, back up Storage files separately." }
    },
    {
      "@type": "Question",
      "name": "When should I enable point-in-time recovery?",
      "acceptedAnswer": { "@type": "Answer", "text": "When losing hours of data would cause serious problems." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera help set up backups and recovery?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, backup strategies, pipelines and restore runbooks." }
    },
    {
      "@type": "Question",
      "name": "Does reliability affect AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through reviews and reputation." }
    }
  ]
}
</script>