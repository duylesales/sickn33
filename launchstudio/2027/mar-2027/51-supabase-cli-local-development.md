---
Title: "Supabase CLI Local Development: Moving an AI-Built App From Dashboard Edits to Migrations"
Keywords: supabase cli local development, supabase migrations, supabase db diff, supabase seed data, supabase staging environment, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Supabase CLI Local Development: Moving an AI-Built App From Dashboard Edits to Migrations

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Supabase CLI Local Development: Moving an AI-Built App From Dashboard Edits to Migrations",
  "description": "How to adopt Supabase CLI local development for an app built with Lovable, Bolt, v0 or Cursor: running the stack locally, capturing the existing schema, creating migrations, diffing dashboard changes, seed data, generated TypeScript types, staging and production environments and deploying through GitHub Actions.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-26",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/supabase-cli-local-development" },
  "citation": [
    { "@type": "CreativeWork", "name": "Supabase Docs: CLI getting started", "url": "https://supabase.com/docs/guides/local-development/cli/getting-started" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Database migrations", "url": "https://supabase.com/docs/guides/deployment/database-migrations" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Seeding your database", "url": "https://supabase.com/docs/guides/local-development/seeding-your-database" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Managing environments", "url": "https://supabase.com/docs/guides/deployment/managing-environments" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Generating TypeScript types", "url": "https://supabase.com/docs/guides/api/rest/generating-types" },
    { "@type": "CreativeWork", "name": "Supabase CLI reference", "url": "https://supabase.com/docs/reference/cli/introduction" }
  ]
}
</script>

Supabase CLI local development is the step most AI-built apps skip, and the one that makes the biggest difference once customers depend on the product. In a typical Lovable or Bolt project, the database grows through a mix of AI-generated SQL, clicks in the Supabase Dashboard and quick fixes in the SQL editor, all applied directly to the production project. There is no record of what changed when, no safe place to test a change and no easy way to recreate the database for a staging environment. One wrong `alter table` in the SQL editor can take your app down, and nobody can say exactly what the schema looked like yesterday.

The Supabase CLI fixes this by running the Supabase stack on your machine, storing every schema change as a migration file in Git and deploying those changes in a controlled way. This guide explains how to move an existing AI-built app to that workflow without losing data or momentum.

## Key Takeaways

- **The Supabase CLI runs a full local Supabase stack**, including database, auth, storage and Studio, so you can test changes safely.
- **Migrations are SQL files in your repository** that describe every schema change in order.
- **Dashboard changes on the remote database bypass migration history** and can make deployments fail; once you use migrations, all schema changes should go through them.
- **Seed files provide repeatable test data** and run after migrations.
- **Generated TypeScript types** keep your frontend in sync with the schema.
- **Staging and production environments with CI deployment** make releases predictable.

## Why Dashboard-Only Development Breaks Down

Working directly in the hosted Dashboard is fast for prototypes. For a live product, it causes recurring problems:

- **No history.** You cannot see when a column or policy changed or who changed it.
- **No testing.** Every change is tested on production, with real customers.
- **No reproducibility.** Creating a staging environment means clicking through the same changes again and hoping nothing is missed.
- **AI drift.** AI tools generate SQL based on what they think the schema is; without a source of truth in the repository, they guess.
- **Risky reviews.** Changes cannot be reviewed in a pull request alongside the code that uses them.

## Step 1: Install the CLI and Start Locally

Supabase's quickstart is two commands: `supabase init` creates a local project configuration in your repository, and `supabase start` launches the Supabase services. When the stack is running, the CLI prints local URLs, including Studio, the local dashboard, and a local email inbox for testing authentication emails, plus the API URL and keys for your local project.

A few practical notes from the documentation:

- `supabase stop` stops the stack without resetting your local database.
- With default ports, you can run one local project per machine; running several requires different port configuration.
- The CLI can be installed globally or as a project dependency; installing it in the project keeps every developer on the same version.

## Step 2: Capture the Existing Schema

Your production database already exists, so the first migration must describe it. Link your local directory to the hosted project and pull the current schema into an initial migration file. Review it carefully: AI-built projects often contain unused tables, duplicate policies, functions in the wrong schema and objects created during experiments. This is a good moment to note clean-up work, but do not mix clean-up into the baseline migration; capture the current state first.

Then run `supabase db reset` locally. It recreates your local database from the migrations and seed data. If the app works against the local stack, your baseline is correct.

## Step 3: Create New Changes as Migrations

From now on, schema changes are written as migrations:

```bash
supabase migration new add_invoices_table
```

This creates a timestamped SQL file in `supabase/migrations`. Write the SQL for the change, including row level security policies, indexes and grants, then apply it locally with `supabase db reset` and test.

If you prefer designing in a visual editor, Supabase supports a diff workflow: make the change in your local Studio, then run `supabase db diff` to generate the SQL for a migration. According to Supabase's documentation, the SQL depends on the configured diff engine, with pg-delta as the default. Always read generated migrations before committing them.

## The One Rule That Prevents Most Pain

Supabase's migration guide is explicit: making schema changes directly on your remote database through the SQL editor or Table Editor bypasses the migration history and will cause `db push` to fail with sync errors. Once you use migrations, all schema changes to your remote database should go through migration files only.

Supabase tracks which migrations have been applied to each database in a `supabase_migrations.schema_migrations` table, while Git tracks the files. These two systems must stay in sync. Agree with everyone on the team, including anyone using AI tools connected to production, that the remote schema is no longer edited by hand.

## Step 4: Seed Data for Realistic Testing

Seed files contain sample data for local development and testing. Supabase's documentation explains that seed files run the first time you run `supabase start` and every time you run `supabase db reset`, after all migrations have been applied. By default, the CLI looks for `supabase/seed.sql`. As a best practice, keep only data insertions in seed files, not schema statements.

Good seed data for an AI-built SaaS includes:

- Several test organisations with different plans.
- Users with each role, including one with no permissions.
- Edge cases: an expired trial, a cancelled subscription, an empty organisation.
- No real customer data. Use invented names and emails.

## Step 5: Generate Types

Supabase can generate TypeScript types from your schema with `supabase gen types typescript`, either from the local database or a remote project, producing a file such as `database.types.ts`. Regenerate types after each migration and commit them. Your frontend then gets type errors when it uses a column that no longer exists, instead of failing at runtime for customers.

## Step 6: Staging, Production and CI

Supabase's environment management guide describes a setup where local development integrates with GitHub Actions to test and release schema changes to separate staging and production projects. A typical flow:

1. A developer creates a migration on a feature branch and tests it locally.
2. A pull request runs tests, including database tests, against a fresh local stack in CI.
3. After merging to a `develop` or `staging` branch, CI pushes migrations to the staging project.
4. After verification, merging to `main` pushes migrations to production.

Each developer, feature branch or git worktree can have its own local database, so parallel work does not collide. Supabase also offers branching features for preview environments; consider them when your team grows.

## Handling Data Migrations Safely

Schema migrations sometimes need data changes: splitting a name column, backfilling a new field, moving data between tables. Guidelines:

- Make changes in small, reversible steps: add the new column, backfill, switch the app, then remove the old column in a later migration.
- Test with a realistic copy of data volumes, because a backfill that is instant locally can lock a large production table.
- Take a backup or confirm point-in-time recovery before large changes.
- Avoid destructive changes in the same release as the code change that depends on them.

## Working With AI Tools Under the New Workflow

AI tools remain useful after the switch. Point them at the migrations folder and generated types as the source of truth, ask them to produce new migration files rather than run SQL against production and review their SQL like any other code. Some AI app builders manage the database themselves; in that case, decide clearly which tool owns schema changes, so you do not end up with two competing sources of truth.

## Edge Functions and Secrets in Local Development

The local stack also runs Supabase Edge Functions, so you can test functions that send emails, call payment providers or process webhooks before deploying them. Keep secrets for local development in a local environment file that is excluded from Git, and use test-mode keys for external services, such as Stripe test keys and sandbox credentials. Never copy production secrets to a developer laptop. Supabase's documentation on managing configuration and secrets explains how local and hosted settings differ. When deploying, set secrets for each hosted project separately, so staging and production never share credentials.

## Onboarding a New Developer or Freelancer

A good test of your local development setup is how fast someone new can start. With migrations, seed data and documented commands, the process should be: clone the repository, install dependencies, run `supabase start`, copy the example environment file and start the app. Within an hour, the new person has a working copy with realistic test data and no access to production customer data. Write these steps in a short README. If onboarding takes days or requires production access, the setup is not finished.

## The Commands You Will Use Most

| Command | What it does | When to use it |
|---|---|---|
| `supabase init` | Creates the local configuration folder in your repository | Once, when adopting the CLI |
| `supabase start` | Starts the local stack in Docker | At the start of a work session |
| `supabase stop` | Stops the stack without resetting the local database | At the end of a work session |
| `supabase migration new <name>` | Creates an empty, timestamped migration file | For every schema change |
| `supabase db diff` | Generates SQL from changes made in local Studio | When designing visually |
| `supabase db reset` | Recreates the local database from migrations and seed data | After writing or pulling migrations |
| `supabase db push` | Applies pending migrations to a linked hosted project | From CI, for staging and production |
| `supabase gen types typescript` | Generates TypeScript types from the schema | After every migration |

Most founders never type these commands themselves. What matters is that your developers, freelancers and CI pipeline use the same small set, documented in the README, so the workflow does not depend on one person's memory.

## What to Check Before Every Migration Reaches Production

A short checklist for reviewing a migration in a pull request keeps mistakes out of production:

- Does every new table have row level security enabled, with policies that match who should read and write it?
- Are destructive statements, such as dropping or renaming columns, separated from the code change that stops using them?
- Will a large backfill or new index lock a busy table, and should it run in smaller batches or outside peak hours?
- Were the TypeScript types regenerated and committed in the same pull request?
- Did the migration pass against a fresh local database in CI, including the seed data?

## Common Mistakes With Supabase CLI Local Development

- Continuing to edit the production schema in the Dashboard after adopting migrations.
- Committing generated migrations without reading them.
- Putting schema statements or real customer data in seed files.
- Forgetting to regenerate TypeScript types after schema changes.
- Pushing migrations directly to production without staging.
- Running large backfills in a single migration on a busy table.

## How LaunchStudio Helps

LaunchStudio moves your AI-built Supabase app to a professional workflow: capturing the existing schema as a baseline, cleaning up policies and functions in reviewed migrations, adding seed data, generating types, setting up staging and production projects and deploying through CI with tests. Your team keeps building quickly, without risky edits to production.

LaunchStudio is powered by Manifera, which has delivered more than 160 software projects with professional development workflows. Manifera serves European clients from Herengracht 420 in Amsterdam and Asian clients from its office on Tras Street in Singapore, with development in Ho Chi Minh City. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: A Column Rename That Took Production Down

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Amstelveen runs a time-tracking SaaS for agencies, built with Lovable and Supabase. To support a new feature, an AI-generated SQL snippet renamed a column directly in the production SQL editor. The frontend still used the old name, and timesheets failed to load for every customer for most of a morning. There was no staging environment and no record of previous schema changes.

LaunchStudio links the project to the CLI, captures the production schema as a baseline migration, removes three unused tables and duplicate policies in reviewed migrations, writes seed data with test agencies and roles, generates TypeScript types, creates a staging project and sets up GitHub Actions to test migrations and deploy them to staging and then production. Direct schema edits in production are stopped by agreement and restricted dashboard access.

**Result:** schema changes are reviewed, tested and deployed in order, and the frontend gets type errors before customers see broken pages.

**Cost & Timeline:** within the Launch & Grow range (from €2,500 to €7,500, fixed price, plus €49 per month for ongoing support), typically two to four weeks.

## Frequently Asked Questions

### (Scenario: an app built in the Supabase Dashboard) Why should I use the Supabase CLI?

It lets you run Supabase locally, store schema changes as migrations in Git, test changes safely and deploy them in a controlled way to staging and production.

### (Scenario: adopting migrations) Can I still edit the schema in the Dashboard?

Locally, yes, and then diff the changes into a migration. Editing the remote production schema directly bypasses migration history and can make db push fail.

### (Scenario: testing with realistic data) What belongs in a seed file?

Sample data for development and testing, such as test organisations and users. Seed files run after migrations on start and db reset; keep schema statements and real customer data out.

### (Scenario: professionalising a startup's workflow) How does Manifera set up development environments for clients?

Manifera's engineers set up local development, migrations, staging environments and CI pipelines. LaunchStudio applies this to AI-built Supabase apps.

### (Scenario: frontend breaking after schema changes) How do generated types help?

Generated TypeScript types reflect the current schema, so code using removed or renamed columns fails at build time rather than in production.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why should I use the Supabase CLI?",
      "acceptedAnswer": { "@type": "Answer", "text": "For local testing, migrations in Git and controlled deployments." }
    },
    {
      "@type": "Question",
      "name": "Can I still edit the schema in the Dashboard?",
      "acceptedAnswer": { "@type": "Answer", "text": "Locally then diff into a migration; not directly on production." }
    },
    {
      "@type": "Question",
      "name": "What belongs in a seed file?",
      "acceptedAnswer": { "@type": "Answer", "text": "Sample test data only, without schema statements or real customer data." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera set up development environments for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Local development, migrations, staging and CI pipelines." }
    },
    {
      "@type": "Question",
      "name": "How do generated types help?",
      "acceptedAnswer": { "@type": "Answer", "text": "They catch schema mismatches at build time." }
    }
  ]
}
</script>
