---
Title: "Playwright End-to-End Tests for AI-Built Apps: The Ten Flows Worth Automating"
Keywords: playwright end-to-end tests, playwright tests for ai-built apps, e2e testing lovable app, playwright supabase auth, playwright ci github actions, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# Playwright End-to-End Tests for AI-Built Apps: The Ten Flows Worth Automating

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Playwright End-to-End Tests for AI-Built Apps: The Ten Flows Worth Automating",
  "description": "A practical guide to Playwright end-to-end tests for apps built with Lovable, Bolt, v0 or Cursor: why AI-built apps need them, the ten user flows worth automating first, handling authentication and test data with Supabase, writing stable locators, running tests in CI on every change and keeping the suite fast and trustworthy.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-07",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/playwright-e2e-tests-ai-built-apps" },
  "citation": [
    { "@type": "CreativeWork", "name": "Playwright Docs: Installation", "url": "https://playwright.dev/docs/intro" },
    { "@type": "CreativeWork", "name": "Playwright Docs: Best Practices", "url": "https://playwright.dev/docs/best-practices" },
    { "@type": "CreativeWork", "name": "Playwright Docs: Authentication", "url": "https://playwright.dev/docs/auth" },
    { "@type": "CreativeWork", "name": "Playwright Docs: Setting Up CI", "url": "https://playwright.dev/docs/ci-intro" },
    { "@type": "CreativeWork", "name": "Playwright Docs: Trace Viewer", "url": "https://playwright.dev/docs/trace-viewer" },
    { "@type": "CreativeWork", "name": "Playwright Docs: Test Generator", "url": "https://playwright.dev/docs/codegen" }
  ]
}
</script>

Playwright end-to-end tests are the safety net most AI-built apps are missing. When you build with Lovable, Bolt, v0 or Cursor, every prompt can change many files at once. The feature you asked for works, and something unrelated, such as the password reset, the invoice download or the team invite, quietly breaks. You find out from a customer. End-to-end tests run your real app in a real browser and click through the flows that matter, so regressions are caught in minutes instead of days.

This guide explains how to start with Playwright in an AI-built app: which flows to test first, how to handle login and test data with Supabase, how to write tests that do not break with every design change and how to run them automatically before each deploy.

## Key Takeaways

- **AI tools change more than you asked for.** End-to-end tests catch unintended changes in flows customers depend on.
- **Start with ten critical flows**, not full coverage. Sign-up, login, payment and the core job of your product come first.
- **Use user-facing locators**, such as roles and labels, so tests survive layout changes.
- **Handle authentication once** and reuse the logged-in state across tests.
- **Create and clean up test data deliberately**, in a separate Supabase project.
- **Run tests in CI on every change**, and keep traces for failed runs.

## Why AI-Built Apps Need End-to-End Tests More Than Others

Traditional code changes tend to be small and targeted. AI-generated changes are often broad: a prompt to "improve the settings page" can rewrite shared components, rename fields or change how data is loaded. Reviewing every line of every change is unrealistic for a solo founder. Automated tests that exercise what users do give you a fast answer to the only question that matters before deploying: does the product still work?

End-to-end tests also document how your product is supposed to behave. When you hand the project to a developer or agency, the test suite tells them which flows are critical and how they work.

## The Ten Flows Worth Automating First

| # | Flow | What the test checks |
| --- | --- | --- |
| 1 | Sign-up | New user can register, confirm and land in the app |
| 2 | Login and logout | Correct credentials work, wrong ones fail, logout clears the session |
| 3 | Password reset | Reset email link works and allows a new password |
| 4 | Core create flow | The main object of your product can be created, such as a booking, project or quote |
| 5 | Core edit and delete | Changes persist; deletes ask for confirmation |
| 6 | Payment or subscription | Checkout in test mode completes and the plan updates |
| 7 | Team invite | An invited user can join the right organisation |
| 8 | Access control | A user cannot open another organisation's record by URL |
| 9 | Export or document | A key download, such as an invoice PDF, works |
| 10 | Settings that matter | Changing a key setting, such as language or notification preference, takes effect |

These ten tests take a few days to write and cover the flows that generate the most support tickets and lost revenue when they break.

## Step 1: Set Up Playwright

The Playwright installation guide shows how to add it to a project with a single command that installs the test runner, browsers and an example configuration. In an AI-built project, add it in the repository that you deploy from, typically after exporting from Lovable or Bolt to GitHub.

Configure a base URL pointing to a staging deployment or a local development server, set a reasonable timeout and enable traces on failure. Start with Chromium only; add Firefox and WebKit later if your users need them.

## Step 2: Write Stable Locators

The Playwright best practices guide recommends locating elements the way users see them: by role, label, placeholder or text, rather than by CSS classes or deep DOM paths. For example, `page.getByRole('button', { name: 'Save booking' })` survives a redesign, while `page.locator('.btn.btn-primary > span')` breaks as soon as v0 changes the styling.

This has a useful side effect: if a test cannot find a button by its accessible name, screen reader users probably cannot either. Tests written this way push your app towards better accessibility.

Where text changes often or appears in several languages, add `data-testid` attributes to key elements and use `getByTestId`. Keep them few and meaningful.

The test generator, described in Playwright's codegen documentation, records your clicks and produces a first draft of a test. It is a good starting point; review the locators it chooses and replace fragile ones.

## Step 3: Handle Authentication Once

Logging in through the interface before every test is slow and makes every test depend on the login flow. The Playwright authentication guide describes logging in once in a setup step, saving the browser's storage state and reusing it in other tests.

With Supabase Auth, create dedicated test users in your staging project, such as an owner, a member and a user from a second organisation. The setup project logs in each user and saves their state to separate files. Tests then declare which user they run as. Keep the login flow itself covered by its own test.

Never run tests against production with real customer accounts. Use a separate Supabase project for testing, with its own keys stored as CI secrets.

## Step 4: Manage Test Data

Flaky tests often come from data: a test expects an empty list, but a previous run left records behind; two tests create a booking with the same name; a test depends on data someone changed manually.

Practical rules:

- **Each test creates the data it needs** through the UI or, faster, through an API call or a seeding function in the setup.
- **Use unique values**, such as a timestamp or random suffix, in names.
- **Clean up after tests**, or reset the staging database on a schedule with a seed script.
- **Do not depend on test order.** Each test should pass when run alone.
- **Keep fixed reference data** in a seed script that runs when the staging database is reset.

For email flows, such as sign-up confirmation and password reset, use a test email inbox service or Supabase's local email testing tool in development, and fetch the link in the test.

## Step 5: Test Access Control Explicitly

Most security problems in AI-built apps are about one user seeing another's data. Add tests that log in as a user from organisation B and try to open organisation A's record URLs directly, call API endpoints with A's IDs and search for A's data. These tests should see "not found" or "no access". They are among the most valuable tests you can write, and they protect you every time an AI change touches queries or policies.

## Step 6: Payments in Test Mode

Stripe and Mollie offer test modes with test cards and payment methods. A test that completes a checkout in test mode, waits for the webhook to update the subscription and checks that premium features unlock catches the most expensive category of bugs. Run it against staging with test keys. Use the payment provider's test cards for failure scenarios, such as a declined card, too.

## Step 7: Run Tests in CI

The Playwright CI guide shows how to run tests in GitHub Actions and other CI systems. A typical setup:

1. On every push and pull request, deploy a preview or start the app in the CI job.
2. Run the Playwright suite against it.
3. Upload the HTML report and traces as artefacts when tests fail.
4. Block merging to the main branch when tests fail.

The trace viewer lets you replay a failed test step by step, with screenshots, network requests and console logs, which makes debugging failures from CI much faster.

## Keeping the Suite Fast and Trusted

A test suite people ignore is worse than none. Keep it trustworthy:

- **Fix or remove flaky tests quickly.** A test that fails randomly teaches everyone to ignore failures.
- **Avoid fixed waits** like `waitForTimeout(3000)`. Use Playwright's auto-waiting and web-first assertions that retry until conditions are met.
- **Run tests in parallel** with isolated data.
- **Keep the critical suite under ten minutes.** Put slower or broader tests in a nightly run.

## What End-to-End Tests Do Not Replace

End-to-end tests are powerful, but they are not the whole testing story. They are slower than unit tests and less precise when they fail. Business rules with many combinations, such as price calculations, availability logic or VAT rules, are better covered by small unit tests that run in milliseconds. Database policies are better tested directly with SQL tests as specific roles. Use Playwright for the journeys a customer takes, and lower-level tests for the rules underneath.

## Working With AI Coding Tools

AI assistants can write Playwright tests well when given clear context. Ask them to follow your conventions: role-based locators, test users from the setup project, unique data and no fixed waits. Review generated tests as carefully as generated features. A test that always passes, because it asserts nothing meaningful, gives false confidence.

You can also use the tests as guardrails for AI changes: ask your assistant to run the test suite after each change and fix failures before presenting the result.

## A Worked Example: The Invite That Broke Silently

A team scheduling app had a working invite flow for months. A prompt to "redesign the settings sidebar" moved the invite component and, in the process, changed the function that assigns the new member's organisation. New invitees landed in an empty personal workspace. No error appeared anywhere. Three customers churned before the founder noticed.

After introducing Playwright, the invite test logs in as an owner, invites a unique email, follows the invite link from the test inbox, completes sign-up and checks that the new member sees the owner's team schedule. When a later change broke the same logic again, the test failed on the pull request within five minutes, and the change was fixed before release.

## Common Mistakes When Starting With Playwright

- Testing against production data.
- CSS selectors tied to generated class names.
- Logging in through the UI in every test.
- Tests depending on each other's data.
- Fixed waits instead of assertions.
- Tests that run only on the founder's laptop, never in CI.

## How LaunchStudio Helps

In a Launch Ready project, we set up Playwright with a staging Supabase project, test users and seed data, write tests for your ten critical flows including access control and payments, connect them to GitHub Actions with traces and reports and add AI project rules so new features come with tests. Launch & Grow keeps the suite running and maintained.

LaunchStudio is backed by Manifera's 120+ engineers, who run automated testing pipelines for client projects across Europe and Asia. Meet us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore. See [Manifera's custom software development services](https://www.manifera.com/services/custom-software-development/) or [plan a free 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: Weekly Releases Without Weekly Surprises

Roos Verbunt built a lesson planning platform for music schools around Tilburg and Waalwijk in Lovable with Supabase. Teachers plan lessons, students book slots and parents pay term fees. Roos released improvements every week, often several prompts per evening. Twice in one month, a release broke something unrelated: first the term fee checkout, then the parent login for families with several children. Each incident cost her a weekend of fixes and apologetic emails.

LaunchStudio set up a GitHub repository connected to the Lovable project, a staging Supabase project with seed data for two music schools and test users for teacher, parent and administrator roles. Playwright tests cover sign-up, login for parents with multiple children, lesson booking, rescheduling, term fee checkout in Stripe test mode, teacher availability changes, invoice download and access control between schools. Tests run on every push in GitHub Actions, with traces uploaded on failure.

Within the first month, the suite caught three regressions before release, including a booking change that let students book slots outside teacher availability. Roos now asks her AI assistant to run the tests after each change.

**Result:** No customer-facing regressions in the following quarter, and Roos releases on Thursday evenings without dreading Friday morning emails.

> *"I used to test by clicking around for an hour and still missed things. Now the tests click through everything in eight minutes, every time."*
> - **Roos Verbunt, Founder, LesRooster (Tilburg)**

**Cost & Timeline:** €3,400 Launch & Grow project, delivered in 2.5 weeks, plus €49 per month for hosting, monitoring and test maintenance.

## Frequently Asked Questions

### Why do AI-built apps need end-to-end tests?

AI tools often change more code than requested, so unrelated flows can break silently. End-to-end tests check critical user journeys automatically before each release.

### Which Playwright tests should I write first?

Start with sign-up, login, password reset, your core create and edit flow, payments, team invites, access control between organisations, key exports and important settings.

### How do I handle Supabase login in Playwright tests?

Create test users in a staging project, log in once in a setup step, save the storage state and reuse it in tests. Keep a separate test for the login flow itself.

### How does Manifera use automated testing in client projects?

Manifera's engineers combine end-to-end, integration and unit tests in CI pipelines for client systems. LaunchStudio brings a focused version of this to AI-built apps.

### Can automated tests protect my SEO?

Yes. CEO Herre Roelevink recommends including checks for key public pages, titles and structured data in your test suite, so a release never accidentally breaks what search engines and AI systems read.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why do AI-built apps need end-to-end tests?",
      "acceptedAnswer": { "@type": "Answer", "text": "Because AI changes can break unrelated flows silently." }
    },
    {
      "@type": "Question",
      "name": "Which Playwright tests should I write first?",
      "acceptedAnswer": { "@type": "Answer", "text": "Ten critical flows, from sign-up and payments to access control." }
    },
    {
      "@type": "Question",
      "name": "How do I handle Supabase login in Playwright tests?",
      "acceptedAnswer": { "@type": "Answer", "text": "Log in once in setup, save storage state and reuse it." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera use automated testing in client projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "End-to-end, integration and unit tests in CI pipelines." }
    },
    {
      "@type": "Question",
      "name": "Can automated tests protect my SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, by checking public pages, titles and structured data on each release." }
    }
  ]
}
</script>