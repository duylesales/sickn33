---
Title: "npm Supply Chain Attacks: Protecting an AI-Built App From Malicious Packages"
Keywords: npm supply chain attacks, npm malicious packages, shai-hulud npm worm, slopsquatting ai hallucinated packages, npm ci lockfile security, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: Technical Solo Founder / Indie Hacker
---

# npm Supply Chain Attacks: Protecting an AI-Built App From Malicious Packages

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "npm Supply Chain Attacks: Protecting an AI-Built App From Malicious Packages",
  "description": "What the 2025 Shai-Hulud worm and similar incidents mean for founders whose AI-built apps depend on hundreds of npm packages: how malicious packages get into a project, why AI coding tools add new risks such as hallucinated package names, and the practical controls, from lockfiles and npm ci to install scripts, update cadence, Dependabot, provenance and credential hygiene, that reduce the risk without freezing development.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-13",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/npm-supply-chain-attacks" },
  "citation": [
    { "@type": "CreativeWork", "name": "CISA: Widespread Supply Chain Compromise Impacting npm Ecosystem", "url": "https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem" },
    { "@type": "CreativeWork", "name": "npm Docs: npm ci", "url": "https://docs.npmjs.com/cli/v10/commands/npm-ci" },
    { "@type": "CreativeWork", "name": "npm Docs: Generating provenance statements", "url": "https://docs.npmjs.com/generating-provenance-statements" },
    { "@type": "CreativeWork", "name": "GitHub Docs: Dependabot", "url": "https://docs.github.com/en/code-security/dependabot" }
  ]
}
</script>

Open the `package.json` of a typical Lovable, Bolt or Cursor project and you will find perhaps thirty dependencies. Run an install and the lockfile lists several hundred, sometimes over a thousand, because every package brings its own. Each one is code written by someone you have never met, running on your laptop, in your build pipeline and often in your users' browsers. npm supply chain attacks target exactly that trust, and 2025 showed how quickly they can spread.

This article explains what happened, how malicious code enters a project and the controls that make sense for a small team building with AI tools.

## What Happened in 2025

On 23 September 2025, the US Cybersecurity and Infrastructure Security Agency published an alert titled "Widespread Supply Chain Compromise Impacting npm Ecosystem". It described a self-replicating worm, publicly known as Shai-Hulud, that had compromised more than 500 packages in the npm registry. Singapore's Cyber Security Agency reported that the campaign began with the compromise of a single popular package. The malicious code harvested credentials such as npm tokens, GitHub tokens and cloud keys from the machines where packages were installed, then used stolen npm tokens to publish infected versions of other packages maintained by the same people, spreading further. Security vendors reported a second wave in November 2025.

CISA's recommendations were practical: review dependencies for affected versions, rotate developer credentials, enable phishing-resistant multi-factor authentication on developer accounts, and turn on protections such as GitHub secret scanning alerts and Dependabot security updates.

The lesson for founders is not that npm is unsafe. It is that a normal `npm install` can run code from hundreds of authors, and your defences must assume one of them may be compromised on any given day.

## How Malicious Code Gets Into a Project

**Compromised maintainers.** An attacker steals a maintainer's credentials, often through phishing, and publishes a malicious version of a legitimate, popular package. Projects that update automatically pull it in.

**Install scripts.** npm packages can define scripts that run automatically during installation. Malicious versions use them to execute code the moment the package is installed, before you ever import it.

**Typosquatting.** Packages with names one character away from popular ones, waiting for someone to mistype.

**Dependency confusion.** Public packages named like a company's internal packages, which build tools may fetch by mistake.

**Abandoned packages.** Old packages taken over by new owners who add malicious code.

## The AI-Specific Risk: Hallucinated Packages

AI coding tools add a new path. Models sometimes suggest importing packages that do not exist, with plausible names that sound like real libraries. Security researchers have shown that such hallucinated names recur, and coined the term "slopsquatting" for registering them in advance with malicious code. If your AI tool suggests `npm install some-plausible-helper` and you or an agent run it without checking, you may install the attacker's package.

AI agents that run commands autonomously make this more likely, because nobody reads each install command. Two habits help: check that every new package exists, is widely used and is maintained before installing it, and configure agents to ask before adding dependencies.

## Control 1: Commit and Respect the Lockfile

The lockfile, `package-lock.json` or the equivalent for your package manager, pins the exact versions of every dependency. Commit it, review changes to it and use `npm ci` in builds. npm's documentation explains that `npm ci` installs exactly what the lockfile specifies and fails if `package.json` and the lockfile disagree, instead of resolving new versions on the fly.

This means a malicious new version of a dependency does not enter your production build unless someone deliberately updates the lockfile.

## Control 2: Do Not Update Instantly

Most malicious versions are detected and removed within days. Updating to brand-new versions the moment they appear maximises exposure. A small delay, for example waiting several days before adopting non-security updates, avoids most short-lived attacks. Some package managers and update tools support a minimum release age setting; use it if available.

Security patches for known vulnerabilities are the exception: apply those promptly, after checking that the patch itself comes from the legitimate maintainers.

## Control 3: Be Careful With Install Scripts

Install scripts are how many malicious packages execute. Options, from lightest to strictest:

- Review which of your dependencies actually use install scripts. Most do not need them.
- Run installs in CI with scripts disabled where your build allows it, and allow them explicitly only for packages that need them.
- Use package managers or settings that require approval for packages with install scripts.

Test changes like this carefully, because some legitimate packages, for example those compiling native code, rely on install scripts.

## Control 4: Automated Dependency Alerts and Updates

GitHub's Dependabot, documented in GitHub's code security docs, alerts you to dependencies with known vulnerabilities and can open pull requests with updates. Enable alerts and security updates. Group routine updates into a weekly or fortnightly batch rather than merging them one by one, and let your CI run tests on each update before merging.

## Control 5: Fewer Dependencies

Every dependency is attack surface. AI-generated code adds libraries freely, sometimes two for the same job. Periodically remove unused packages and replace trivial ones with native code. The fewer authors you trust, the fewer can betray that trust.

## Control 6: Prefer Packages With Provenance and Good Hygiene

npm supports provenance statements, which, as npm's documentation describes, link a published package to the source repository and build that produced it. Packages with provenance, active maintenance, multiple maintainers and good security practices are lower risk. Tools such as the OpenSSF Scorecard assess open-source projects on such criteria. You do not need to audit every package; apply extra scrutiny when choosing new, important ones.

## Control 7: Protect the Credentials That Worms Steal

Shai-Hulud harvested tokens from developer machines and CI. Limit what such malware can find:

- Use separate, limited development keys locally, not production keys.
- Keep production secrets in your hosting and CI secret stores, not in local files.
- Enable phishing-resistant MFA on GitHub, npm and cloud accounts.
- Use short-lived credentials in CI where possible.
- Scope tokens to the minimum permissions and repositories.
- Turn on GitHub secret scanning and push protection.

If a compromised package runs on your laptop and finds only a low-limit development key, the damage is contained.

## Control 8: Watch the Build and the Browser

Malicious code can end up in your frontend bundle, where it runs in users' browsers and can steal sessions or payment details. A Content Security Policy that restricts where scripts can load from and where data can be sent limits that damage. Monitoring for unexpected outbound requests in production is another early signal.

## Choosing a New Package: A Two-Minute Check

Before adding any new dependency, whether you or an AI tool suggested it, run through a short check:

1. **Does it exist under exactly this name?** Compare with the official documentation or repository, not just the search result.
2. **Is it widely used?** Weekly downloads and dependents give a rough signal; a package with almost no usage deserves extra scrutiny.
3. **Is it maintained?** Look at recent releases, open issues and whether security reports get answered.
4. **Who maintains it?** One anonymous maintainer is a higher risk than an organisation or a team.
5. **Does it run install scripts?** If so, why?
6. **Do you need it?** Could a few lines of your own code or a browser API do the same job?

This takes less time than debugging a dependency conflict, and it is exactly the step that automated agents skip.

## Private Packages and Internal Code

If you publish shared code between your own projects, for example a design system or utilities, publish it under a scope you own and configure your package manager so that scoped packages are always fetched from your registry. This prevents dependency confusion, where a public package with the same name as your internal one is installed instead. Even a two-person team with two repositories can run into this if shared code is published carelessly.

## What to Do When an Incident Is Announced

When a security advisory names compromised packages:

1. **Check your lockfiles** for the affected package names and versions, in every repository and branch.
2. **Check CI logs** for installs during the affected period.
3. **If affected, treat machines and pipelines that installed the package as compromised**: rotate credentials that were reachable from them, review account activity and rebuild from a clean state.
4. **Pin or downgrade** to a safe version and rebuild.
5. **Record what you checked**, for customers who ask.

Having a lockfile in Git and a list of where your credentials live turns this from a panic into a checklist.

## Talking About It With Customers

Business customers increasingly ask about software supply chain security in questionnaires: how you manage dependencies, how quickly you patch and whether you could produce a list of components. A short, honest description of your controls, such as locked builds, automated alerts and a defined update rhythm, answers most of these questions and shows maturity beyond your size.

## A Practical Baseline for Small Teams

| Control | Effort | Benefit |
| --- | --- | --- |
| Commit lockfile, use `npm ci` in builds | Low | Prevents surprise versions in production |
| Delay non-security updates by several days | Low | Avoids most short-lived malicious releases |
| Dependabot alerts and grouped updates | Low | Known vulnerabilities handled steadily |
| Agents ask before adding dependencies | Low | Reduces hallucinated and unnecessary packages |
| Development keys locally, production keys in secret stores | Medium | Limits what stolen credentials can do |
| MFA on GitHub, npm, cloud accounts | Low | Protects your own publishing and access |
| Review install scripts | Medium | Reduces automatic code execution |
| Quarterly dependency clean-up | Medium | Smaller attack surface |

## How LaunchStudio Helps

As part of a Launch Ready project, we review your dependency tree, remove unused and duplicate packages, lock builds to the lockfile, set up Dependabot with a sensible cadence, review install scripts, separate development and production credentials, enable account protections and configure your AI tools to ask before adding packages. We also prepare a short incident checklist for the next advisory.

Behind LaunchStudio is Manifera's team of 120+ seasoned engineers, who maintain long-running JavaScript and TypeScript applications for enterprise clients. The team works with you from Herengracht 420 in Amsterdam and Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See Manifera's [technology stack](https://www.manifera.com/about-us/manifera-technologies/) or [get a first estimate](https://launchstudio.eu/#calculator).

## Real example

### An AI-Native Founder in Action: A Transcription SaaS During the Worm Week

Mila Hofman runs an AI transcription and show-notes service for Dutch podcasters, built with Cursor on Next.js. Her project had 41 direct dependencies and more than 900 in the lockfile. Builds on her hosting platform ran `npm install`, not `npm ci`, and the lockfile was not committed. Her laptop held production keys for the AI provider, Supabase and Stripe in a local `.env` file, and Cursor's agent mode regularly installed packages it suggested.

When the npm worm was reported, Mila had no quick way to tell whether her builds had pulled an affected version, because the exact versions installed in recent builds were not recorded. She contacted LaunchStudio the same afternoon.

LaunchStudio reconstructed recent build logs from the hosting platform and found no affected versions, then rotated all production keys as a precaution and moved them into hosting secrets, leaving only low-limit development keys on Mila's laptop. The team committed a lockfile, switched builds to `npm ci`, enabled Dependabot alerts with grouped weekly updates and a waiting period for non-security releases, and removed nine unused or duplicate packages. Cursor's agent was configured to ask before adding dependencies, and a project rule requires checking that new packages exist and are maintained. Multi-factor authentication was enabled on GitHub and npm, and a Content Security Policy limited outbound connections from the frontend.

**Result:** When the second wave of the worm was reported weeks later, Mila checked her lockfile against the published list in ten minutes and confirmed she was unaffected. A later agent suggestion of a package that did not exist was caught by the new rule before installation.

> *"During the first week I had no idea what was actually running in my builds. During the second wave I checked one file and went back to work."*
> - **Mila Hofman, Founder, Shownotes.ai (Amsterdam)**

**Cost & Timeline:** €2,000 Launch Ready project, completed in 6 working days, with key rotation on day one.

## Frequently Asked Questions

### Can I avoid npm supply chain risk by not updating dependencies?

Not updating avoids new malicious versions but leaves known vulnerabilities in place. The balance is to lock versions, update deliberately with a short delay for routine releases and apply security patches promptly after checking them.

### Are AI coding tools making supply chain attacks worse?

They add risks: suggesting non-existent packages that attackers can register, adding dependencies freely and running installs without review. Configuring agents to ask before installing and checking every new package reduces those risks considerably.

### What should I do if a package I use is reported as compromised?

Check your lockfiles and build logs for the affected versions. If you installed them, treat affected machines and pipelines as compromised: rotate reachable credentials, review account activity and rebuild cleanly with a safe version.

### How does Manifera manage dependencies across long-running projects?

Manifera's teams lock dependency versions, update on a schedule with automated tests, review new libraries before adoption and keep production credentials away from developer machines. LaunchStudio applies the same routine to founder projects.

### Does dependency security matter for SEO or AI visibility?

Indirectly. Compromised scripts can inject spam, redirects or malware into pages, which search engines may flag and AI answer engines may avoid citing. CEO Herre Roelevink treats clean dependencies as part of protecting a product's reputation, not just its code.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Can I avoid npm supply chain risk by not updating dependencies?",
      "acceptedAnswer": { "@type": "Answer", "text": "No; lock versions, update deliberately with a delay and patch known vulnerabilities promptly." }
    },
    {
      "@type": "Question",
      "name": "Are AI coding tools making supply chain attacks worse?",
      "acceptedAnswer": { "@type": "Answer", "text": "They add risks like hallucinated packages; make agents ask before installing." }
    },
    {
      "@type": "Question",
      "name": "What should I do if a package I use is reported as compromised?",
      "acceptedAnswer": { "@type": "Answer", "text": "Check lockfiles and logs; if affected, rotate credentials and rebuild cleanly." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera manage dependencies across long-running projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "Locked versions, scheduled updates with tests and production keys away from laptops." }
    },
    {
      "@type": "Question",
      "name": "Does dependency security matter for SEO or AI visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly; compromised scripts can inject spam or malware that harms reputation." }
    }
  ]
}
</script>
