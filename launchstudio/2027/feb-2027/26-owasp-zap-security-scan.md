---
Title: "OWASP ZAP Scan for AI-Built Apps: Running Your First Automated Security Test"
Keywords: owasp zap scan for ai-built apps, zap baseline scan, zap github action, automated security testing saas, dast scan lovable app, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# OWASP ZAP Scan for AI-Built Apps: Running Your First Automated Security Test

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "OWASP ZAP Scan for AI-Built Apps: Running Your First Automated Security Test",
  "description": "A practical introduction to running an OWASP ZAP scan against an app built with Lovable, Bolt, v0 or Cursor: what ZAP is, the difference between baseline and full scans, scanning safely and legally, scanning authenticated areas, reading and triaging alerts, adding a baseline scan to GitHub Actions and understanding what automated scanning cannot find.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-12",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/owasp-zap-security-scan" },
  "citation": [
    { "@type": "CreativeWork", "name": "ZAP: Getting Started", "url": "https://www.zaproxy.org/getting-started/" },
    { "@type": "CreativeWork", "name": "ZAP Docs: Baseline Scan", "url": "https://www.zaproxy.org/docs/docker/baseline-scan/" },
    { "@type": "CreativeWork", "name": "ZAP Docs: Full Scan", "url": "https://www.zaproxy.org/docs/docker/full-scan/" },
    { "@type": "CreativeWork", "name": "ZAP Baseline GitHub Action", "url": "https://github.com/zaproxy/action-baseline" },
    { "@type": "CreativeWork", "name": "ZAP Docs: Alerts", "url": "https://www.zaproxy.org/docs/alerts/" },
    { "@type": "CreativeWork", "name": "OWASP Web Security Testing Guide", "url": "https://owasp.org/projects/web-security-testing-guide" }
  ]
}
</script>

An OWASP ZAP scan for AI-built apps is one of the quickest ways to get an outside view of your application's security without hiring anyone. ZAP is a free, open-source web application security scanner. Point it at your staging environment, and within minutes it reports missing security headers, cookie problems, information leaks and, with deeper scans, potential injection and cross-site scripting issues. For a founder who built with Lovable, Bolt, v0 or Cursor and has never had a security test, the first report is often eye-opening.

This guide explains what ZAP does, how to run your first scan safely, how to handle logged-in areas, how to read the results without panic and how to run a baseline scan automatically on every release.

## Key Takeaways

- **ZAP is a dynamic scanner**: it tests your running app from the outside, like an attacker would.
- **The baseline scan is passive and safe** to run often; the full scan actively attacks and belongs in staging only.
- **Only scan applications you own or are authorised to test.**
- **Authenticated scanning matters**, because most of your app is behind login.
- **Triage alerts by risk and confidence**, and fix configuration issues first; they are quick wins.
- **Scanners miss access control and business logic flaws.** Use ZAP alongside manual testing.

## What ZAP Is

ZAP's getting started guide describes it as a tool that sits between your browser and the web application as a proxy, observing and modifying traffic, and that can also crawl and scan applications automatically. This kind of testing is called dynamic application security testing, or DAST, because it tests the running application rather than reading source code.

ZAP can be used in several ways: a desktop application with a graphical interface, automated scans in Docker containers and integrations with CI systems such as GitHub Actions. For founders, the automated scans are the easiest place to start.

## Baseline Scan Versus Full Scan

| Aspect | Baseline scan | Full scan |
| --- | --- | --- |
| What it does | Spiders the app and passively analyses responses | Spiders and actively sends attack payloads |
| Risk to the app | Very low, normal requests only | Can create data, trigger emails and stress the app |
| Duration | Minutes by default | Can take much longer |
| Finds | Missing headers, cookie flags, information disclosure, some misconfigurations | Also potential injection, XSS and other vulnerabilities |
| Where to run | Staging, and carefully production | Staging or a dedicated test environment only |

The ZAP documentation for the baseline scan explains that it runs the spider for a limited time, waits for passive scanning to finish and reports warnings without performing attacks. The full scan documentation explains that it also runs an active scan, which does perform attacks.

## Scan Safely and Legally

Before scanning:

- **Only scan what you own or have written permission to test.** Scanning third-party services, including your providers' domains, without permission may breach their terms and the law.
- **Use a staging environment** with test data, its own database and sandbox payment and email providers. Active scans submit forms, which can create records and send emails.
- **Tell your hosting provider if their terms require it**, and avoid scanning during busy periods on shared infrastructure.
- **Exclude dangerous routes** in active scans, such as "delete account" or bulk operations, unless the environment can be reset.

## Step 1: Run a Baseline Scan Against Staging

The simplest way to run ZAP is with Docker, using the baseline scan script and your staging URL. The output lists alerts with their risk level and how many URLs are affected, and can generate an HTML report.

Typical first findings for AI-built apps:

- Missing `Content-Security-Policy` header.
- Missing anti-clickjacking protection.
- Missing `Strict-Transport-Security`.
- `X-Content-Type-Options` not set.
- Cookies without `Secure`, `HttpOnly` or `SameSite` attributes where relevant.
- Server or framework versions disclosed in headers.
- Information in comments, error pages or source maps.

Most of these are configuration fixes at the hosting level and can be resolved in an afternoon. They are also exactly what customers' security teams check first with their own tools, so fixing them early avoids awkward questions during sales conversations.

## Step 2: Scan the Authenticated Areas

A scan that only sees your login page misses most of your app. ZAP supports authenticated scanning in several ways, including recording a login, using scripts and supplying a session token. For a Supabase-based single-page app, a practical approach is to create a test user in staging, obtain a valid access token and configure ZAP to send it with requests, while excluding the logout URL so the scan does not end its own session.

Authenticated scanning is more complex to set up, and single-page apps can be harder for crawlers to explore. ZAP includes an AJAX spider that uses a browser to crawl JavaScript-heavy apps. Expect some trial and error the first time, and document the working configuration so the next scan takes minutes.

## Step 3: Read and Triage the Results

The ZAP alerts documentation lists the alerts ZAP can raise, with descriptions and references. Each alert in your report includes a risk level, such as high, medium, low or informational, and a confidence level. Triage them:

1. **High and medium risk with medium or high confidence**: verify manually and fix first.
2. **Configuration alerts**, such as missing headers: fix in bulk at the hosting or middleware level.
3. **Low and informational**: review, fix what is cheap and document accepted risks.
4. **False positives**: mark them in a rules configuration file so future scans stay readable.

Do not panic at the number of alerts. One missing header on 200 pages appears as one alert with many instances, and fixing it once resolves them all.

## Understanding a Typical First Report

A first ZAP report can look alarming, so it helps to know what the common alerts mean in plain language:

- **Content Security Policy header not set**: the browser has no instructions about which scripts may run, so an XSS bug would be easier to exploit. Fix with a carefully built CSP.
- **Missing anti-clickjacking header**: other sites can frame your app. Fix with `frame-ancestors` and `X-Frame-Options`.
- **Strict-Transport-Security header not set**: browsers may try plain HTTP first. Fix by sending the header on HTTPS responses.
- **Cookie without Secure or SameSite attribute**: cookies may travel over insecure connections or with cross-site requests. Fix in your auth or framework settings.
- **Server leaks version information**: headers reveal software versions, helping attackers pick exploits. Remove or generalise them.
- **Information disclosure in error messages or comments**: stack traces, SQL errors or internal notes are visible. Return generic errors and strip comments from production builds.
- **Timestamp or private IP disclosure**: usually informational, but worth a quick look.

None of these alone means you have been hacked. Together, they show how much protection your app has beyond its own code, and fixing them raises the bar for every attack.

## Step 4: Automate the Baseline Scan

The ZAP baseline GitHub Action runs a baseline scan in your CI pipeline. A typical setup runs it against your staging or preview deployment after each merge to the main branch, uploads the report as an artefact and fails the workflow on new warnings above a threshold. A rules file lets you set which alerts fail the build, which only warn and which are ignored.

Automating the baseline scan catches regressions such as a hosting change that drops security headers or a new route that leaks error details. It takes minutes to run and needs no maintenance beyond occasional rule updates.

## Step 5: Run Full Scans Periodically

Run an active full scan against staging before major releases or quarterly, with a reset of test data afterwards. Review the findings carefully: active scan results need more verification, because the scanner infers vulnerabilities from responses. Confirmed issues, such as reflected input that could lead to XSS or error messages suggesting injection, need fixes in code and a re-test.

## Turning Findings Into Tasks

A report is only useful if it leads to changes. Create one task per root cause rather than per alert instance: "Configure security headers on hosting" covers several alerts at once. Assign each task a priority based on risk and effort, and link it to the alert IDs so you can verify the fix with the next scan. Record accepted risks with a short reason and a review date, so a future scan or auditor understands the decision.

## What ZAP Will Not Find

Automated scanners are strong at configuration and pattern-based issues. They are weak at:

- **Broken access control**: whether user A can open user B's records. The scanner does not know which data belongs to whom.
- **Business logic flaws**: negative quantities, skipped payment steps, coupon reuse.
- **Row Level Security mistakes** in Supabase accessed directly through the API with the anon key.
- **Secrets in frontend bundles**, unless specific rules detect patterns.
- **Authentication design problems**, such as weak recovery flows.

The OWASP Web Security Testing Guide covers manual techniques for these areas. For AI-built apps, access control and RLS testing are the most important manual additions, because they are where the most serious findings usually are.

## Combining ZAP With Other Checks

A practical security routine for a small SaaS:

- ZAP baseline scan on every deploy to staging.
- Dependency scanning with Dependabot or similar.
- Secret scanning in the repository.
- Automated access control tests with two organisations.
- A quarterly full ZAP scan and manual review of new features.
- An independent penetration test when customers require it.

## Common Mistakes When Using ZAP

- Running active scans against production with real customer data.
- Scanning only the public homepage and concluding the app is secure.
- Ignoring the report because of the number of alerts.
- Not configuring authentication, so most routes are never tested.
- Treating a clean ZAP report as proof that access control is correct.
- Scanning third-party services without permission.
- Letting the report sit in a folder without turning findings into tasks.
- Changing scan rules to hide alerts instead of fixing the underlying configuration.
- Running scans against preview deployments that share the production database.

## How LaunchStudio Helps

In a Launch Ready project, we run baseline and authenticated scans against your staging environment, triage and fix the findings, configure security headers and cookies, add the ZAP baseline scan to GitHub Actions with sensible rules and complement it with manual access control and RLS testing. You get a clean baseline and a pipeline that keeps it clean.

LaunchStudio is backed by Manifera's 120+ engineers, who integrate security testing into delivery pipelines for client projects. Meet us at Herengracht 420 in Amsterdam; testing and fixes are carried out at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development services](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: The First Security Report

Niels Haverkamp built a quoting and invoicing tool for independent electricians around Almere and Lelystad in Bolt.new with Supabase. A trade association wanted to recommend the tool to its members and asked whether it had ever been security tested. Niels downloaded ZAP, ran a baseline scan against his live site and received a report with 23 alert types. He did not know which ones mattered.

LaunchStudio set up a staging environment with test data and ran baseline and authenticated scans there. Most alerts were missing security headers and cookie attributes, which were fixed at the hosting level in one change. The authenticated scan showed detailed error messages from an Edge Function, including stack traces, and source maps publicly available in production. Manual testing, which the scanner could not do, found that two tables allowed any logged-in electrician to read other electricians' customer lists through the Supabase API.

The team fixed the RLS policies first, removed public source maps and detailed errors, configured headers, CSP and cookies and added the ZAP baseline action to GitHub with a rules file. Access control tests with two test companies now run on every deploy.

**Result:** The follow-up baseline scan showed only informational alerts, the access control issue was closed before the association's recommendation went out and Niels shared a short security summary with the association's board.

> *"The scanner gave me a long list, and the most important problem was not even on it. Now I have both: automated checks and someone who tested what the scanner cannot see."*
> - **Niels Haverkamp, Founder, ElektroOfferte (Almere)**

**Cost & Timeline:** €2,100 Launch Ready project, completed in 6 working days.

## Frequently Asked Questions

### What is OWASP ZAP?

ZAP is a free, open-source dynamic application security testing tool that tests running web applications from the outside, through passive analysis and active attack scans.

### Is it safe to run a ZAP scan against production?

A baseline scan is passive and generally low risk, but run it carefully. Active full scans send attack payloads and can create data or send emails, so run them only against staging.

### Can ZAP scan pages behind a login?

Yes, with authentication configured, for example by supplying a session token or recording a login. Without it, most of your app remains untested.

### How does Manifera use automated scanning in client projects?

Manifera's engineers run automated scans in CI, triage results with developers and combine scanning with manual testing of access control and business logic. LaunchStudio applies this to AI-built apps.

### Can fixing scan findings help SEO?

Some can. CEO Herre Roelevink notes that HTTPS enforcement and clean error handling improve trust signals and user experience, and a secure site avoids the incidents that harm search and AI reputation.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is OWASP ZAP?",
      "acceptedAnswer": { "@type": "Answer", "text": "A free, open-source scanner that tests running web applications." }
    },
    {
      "@type": "Question",
      "name": "Is it safe to run a ZAP scan against production?",
      "acceptedAnswer": { "@type": "Answer", "text": "Baseline carefully yes; full active scans only on staging." }
    },
    {
      "@type": "Question",
      "name": "Can ZAP scan pages behind a login?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, once authentication is configured." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera use automated scanning in client projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "Automated CI scans plus manual access control and logic testing." }
    },
    {
      "@type": "Question",
      "name": "Can fixing scan findings help SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Some fixes, like HTTPS and clean errors, support trust and experience." }
    }
  ]
}
</script>