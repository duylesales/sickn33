---
Title: "Secret Scanning With Gitleaks and GitHub: Catching Leaked Keys Before Attackers Do"
Keywords: secret scanning with gitleaks and github, secret scanning, gitleaks pre-commit, github push protection, leaked api keys git history, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# Secret Scanning With Gitleaks and GitHub: Catching Leaked Keys Before Attackers Do

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Secret Scanning With Gitleaks and GitHub: Catching Leaked Keys Before Attackers Do",
  "description": "A practical setup guide for secret scanning in AI-assisted development: where API keys leak when you build with Lovable, Bolt, Cursor or Claude Code, how GitHub secret scanning and push protection work, running Gitleaks locally and in CI, scanning existing history, handling false positives, responding to a leak with rotation first, cleaning history and keeping AI agents away from secret files.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-13",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/secret-scanning-gitleaks-github" },
  "citation": [
    { "@type": "CreativeWork", "name": "GitHub Docs: About secret scanning", "url": "https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning" },
    { "@type": "CreativeWork", "name": "GitHub Docs: About push protection", "url": "https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection" },
    { "@type": "CreativeWork", "name": "Gitleaks", "url": "https://github.com/gitleaks/gitleaks" },
    { "@type": "CreativeWork", "name": "GitHub Docs: Removing sensitive data from a repository", "url": "https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository" }
  ]
}
</script>

Every AI-built project has secrets: the Stripe key, the Supabase server key, the OpenAI or Anthropic key, the email provider's API token, the webhook signing secret. Every one of them is one careless commit away from being public. Automated scanners trawl public repositories continuously, and leaked cloud and AI keys are often abused within hours. Secret scanning is the safety net that catches a key on its way into your repository, or tells you quickly when one already slipped through.

The good news: it is cheap and fast to set up. This guide shows how to combine GitHub's built-in features with Gitleaks so that leaks are blocked early and found if they happen.

## Key Takeaways

- **AI workflows create new leak paths**: generated config files, agent logs, pasted prompts and exported projects.
- **Prevention comes first**: secrets live in environment settings and secret managers, never in code.
- **Scan at three moments**: before commit with Gitleaks, at push with GitHub push protection and continuously with GitHub secret scanning and CI.
- **Scan existing history once**, because old commits are often where the worst keys are.
- **When a key leaks, rotate first.** Cleaning history comes second and never replaces rotation.

## Where Secrets Leak in AI-Assisted Development

The classic leak is a developer committing a `.env` file. AI-assisted development adds several more:

- **Generated configuration.** Tools sometimes write keys straight into source files, such as a `supabase.ts` or `config.js`, because that makes the code work immediately.
- **Exports and syncs.** Projects exported from a builder to GitHub can include files you never looked at.
- **Agent sessions.** Coding agents that read your project can print environment values in terminal output, logs or summaries, which then end up in tickets or chat.
- **Pasted prompts.** Founders paste error messages that include connection strings into AI chats, forums or issue trackers.
- **Test fixtures.** Real keys copied into test files "temporarily".
- **Screenshots and screen recordings** of settings pages shared for help.

Scanning catches the ones that reach Git. The others need habits.

## Layer 0: Keep Secrets Out of Code in the First Place

Before any scanner, set the rule: secrets live in your hosting provider's environment settings, your Edge Function secrets or a secret manager. Locally, they live in `.env` files listed in `.gitignore`. Code reads them from the environment. Public values, such as a Supabase publishable key, may be in frontend configuration; everything else stays server-side.

Add a `.env.example` with placeholder values to the repository, so collaborators and AI tools know which variables exist without seeing real values.

## Layer 1: GitHub Secret Scanning

GitHub's documentation explains that secret scanning searches repositories for known types of secrets, such as API keys and tokens issued by partner providers, and alerts you when it finds them. For many supported partners, GitHub can also notify the provider, which may revoke the key automatically.

Turn it on in your repository settings under security. Check which features are available for your repository type and plan, since availability differs between public and private repositories and between plans. CISA's September 2025 alert on the npm supply chain compromise explicitly recommended enabling GitHub secret scanning alerts, along with other repository protections, as part of basic hygiene.

## Layer 2: Push Protection

Push protection, described in GitHub's documentation, blocks a push that contains a recognised secret before it reaches the repository. The developer sees which secret was detected and where, and must remove it or explicitly bypass the block with a reason.

This is the most valuable layer for small teams, because it stops the leak before it exists. Enable it, and agree as a team that bypassing requires a good reason, such as a confirmed false positive.

## Layer 3: Gitleaks Before Commit

Gitleaks is an open-source tool that detects secrets in Git repositories and files using rules for common key formats plus generic patterns. It runs locally, in CI and as a pre-commit hook.

A pre-commit hook runs Gitleaks on staged changes every time you commit. If it finds something, the commit is blocked. The popular pre-commit framework makes this easy to install for everyone working on the project. Benefits over relying only on GitHub:

- It catches secrets before they are even committed locally, so they never enter history.
- It covers generic patterns and custom rules, such as your own internal token format.
- It works with any Git host.

## Layer 4: Gitleaks in CI

Hooks can be skipped or not installed on a new laptop. Run Gitleaks in your continuous integration pipeline, for example as a GitHub Actions step, on every pull request and push. If it finds a secret, the build fails. This catches what slipped past local hooks and gives you a record.

## Scanning Existing History

Most founders who set this up for the first time find something in their history. Run Gitleaks once over the full history of every repository, including old branches. Typical finds:

- An early `.env` committed in the first week, before `.gitignore` existed.
- A key hard-coded during a debugging session and removed a commit later.
- Credentials in a deleted test file.

Treat every real finding as a leaked secret, even if it was removed long ago and the repository was always private. Private repositories get shared, forked, cloned onto laptops and connected to third-party tools.

## Handling False Positives

Generic rules sometimes flag random-looking strings that are not secrets, such as hashes, test fixtures or example values. Handle them deliberately:

- Use Gitleaks' allow-list configuration for known safe patterns or files.
- Mark specific lines as allowed with the documented inline comment, sparingly.
- Replace realistic-looking fake keys in tests with obviously fake ones.

Do not respond to noise by turning scanning off. A scanner people ignore is worse than none, because it creates false confidence.

## When a Secret Leaks: Rotate First

The order matters:

1. **Rotate the secret immediately.** Create a new key with the provider, deploy it to your environments and revoke the old one. Assume the old one is compromised.
2. **Check for misuse.** Review the provider's logs and dashboards: unexpected API usage, new resources, payouts, emails sent, database activity.
3. **Assess impact.** If personal data could have been accessed, start a GDPR breach assessment.
4. **Clean up the repository**, if appropriate. GitHub's guide on removing sensitive data from a repository describes rewriting history with tools such as `git filter-repo` and the steps needed afterwards. Rewriting is disruptive and does not remove copies already cloned or cached, which is why rotation comes first.
5. **Fix the cause.** Why did it leak, and which layer should have caught it?

## Keeping AI Agents Away From Secrets

Coding agents need access to your project, but they rarely need your real secrets:

- **Exclude secret files from agent context** where your tool supports it, using ignore files or permission settings that prevent reading `.env` files.
- **Give agents development keys** with limited permissions and spending caps, never production keys.
- **Review agent output before sharing**: summaries, logs and commit messages can contain values the agent read.
- **Add a project rule**: "Never write secrets into source files. Read configuration from environment variables. Never print secret values."

## Secrets in CI and Hosting

CI pipelines need secrets to deploy. Store them in the platform's secret store, scope them to the jobs that need them, avoid printing them in logs and prefer short-lived credentials, such as OpenID Connect between your CI and cloud provider, over long-lived keys where possible. Review who can edit workflows, because anyone who can change a workflow can usually read its secrets.

## Secrets Outside Git

Scanning Git is necessary but not sufficient. Secrets also turn up in places no repository scanner looks:

- **Issue trackers and chat tools**, where error messages and configuration snippets are pasted.
- **Shared documents** used for onboarding freelancers, often containing "all the logins".
- **Browser-based builders** whose project settings contain keys visible to every collaborator.
- **Hosting dashboards** where every team member can read every environment variable.
- **Old laptops** of former collaborators with cloned repositories and `.env` files.

Use a password manager with shared vaults for credentials people genuinely need, limit dashboard access to people who need it, remove access when collaborations end and rotate keys after anyone with access leaves. A short, scheduled rotation of the most powerful keys, for example every six months, limits how long any forgotten copy stays useful.

## Teaching the Habit

Tools catch mistakes; habits prevent them. When someone, including you, is blocked by push protection or a pre-commit hook, treat it as a small win rather than an annoyance: the system worked. Share a two-minute explanation with every new collaborator: where secrets live, how to add a new one, what to do if a scanner blocks a commit and who to tell if a key may have leaked. Founders who make this routine rarely need the response plan.

## A Setup Checklist

| Step | Time needed |
| --- | --- |
| Move all secrets to environment settings, add `.env` to `.gitignore` | 30 to 60 minutes |
| Enable GitHub secret scanning and push protection | 5 minutes |
| Add Gitleaks pre-commit hook | 15 minutes |
| Add Gitleaks to CI | 15 minutes |
| Scan full history and rotate anything found | 1 to 3 hours |
| Configure agent ignore rules and project instructions | 15 minutes |
| Document the response process | 30 minutes |

For less than a day of work, most of the risk disappears.

## How LaunchStudio Helps

In a Launch Ready project, we move secrets out of code, set up GitHub secret scanning, push protection and Gitleaks locally and in CI, scan your full history, coordinate rotation of anything found, configure your AI tools to stay away from secret files and write a short response plan. If a key has already leaked, we start with rotation and misuse checks the same day.

LaunchStudio is backed by Manifera, a software development company with 11+ years of experience and a CEO, Herre Roelevink, whose earlier company CFLW Cyber Strategies worked with TNO on monitoring leaked data on the dark web. Meet us at Herengracht 420 in Amsterdam; engineering is done at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Read about [Manifera](https://www.manifera.com/about-us/) or [describe your project](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: A Slot-Booking Tool With Keys in Its First Commit

Roel Janssens built a dock slot-booking tool for warehouses and transport companies around Venlo with Claude Code on Next.js, Supabase and a transactional email provider. Carriers book unloading slots; warehouses see the day's schedule and receive automatic notifications. The repository was private and shared with a freelance designer and, later, a potential acquirer's technical team for a first look.

When LaunchStudio ran Gitleaks over the full history during a pre-due-diligence review, it found six secrets: the Supabase service role key and the email provider key in the very first commit, before `.gitignore` existed; a Google Maps key hard-coded in a component; a Stripe test key in a test file; and two values in a debugging script Claude Code had written and committed months earlier. None were in the current code, so Roel had assumed they were gone.

LaunchStudio rotated every production secret the same day, checked the provider dashboards for unusual activity and found none, and restricted the new Maps key by domain. The team then enabled GitHub secret scanning and push protection, added Gitleaks as a pre-commit hook and as a required CI check, configured Claude Code's permissions so it could not read `.env` files, gave the agent separate development keys with low limits and added a `.env.example`. After discussing the trade-offs, Roel chose to rewrite the history with `git filter-repo` before sharing the repository again, following GitHub's guidance.

**Result:** The acquirer's technical review found a clean history, documented secret management and active scanning, and noted it as a positive point. In the following two months, push protection blocked two accidental commits of keys, both caught before they reached GitHub.

> *"I thought deleting a key from the code meant it was gone. It was sitting in my first commit the whole time. Now my laptop and GitHub both refuse to let a key through."*
> - **Roel Janssens, Founder, Dockslot (Venlo)**

**Cost & Timeline:** €1,400 Launch Ready project, completed in 4 working days, with all rotations on day one.

## Frequently Asked Questions

### My repository is private. Do I still need secret scanning?

Yes. Private repositories are shared with collaborators, connected to tools, cloned to laptops and sometimes made public by mistake. Secrets in a private repository are only as safe as every person and system with access to it.

### Is deleting the file with the key enough?

No. The key remains in Git history and in every existing clone. Rotate the key first, then decide whether to rewrite history. Rewriting alone never makes a leaked key safe again.

### Should I use GitHub secret scanning or Gitleaks?

Both. GitHub's features cover known provider formats, can notify providers and block pushes. Gitleaks runs before commit, supports generic and custom rules and works in any CI. Together they catch more than either alone.

### How does Manifera manage secrets across many client projects?

Manifera's teams keep secrets in managed stores per environment, scan repositories automatically and rotate keys on a schedule and whenever people leave a project. LaunchStudio applies a lightweight version of that practice to founders' repositories.

### Can leaked keys show up in search engines?

Yes. Public code, pasted configuration and misconfigured websites are crawled and archived, and specialised tools search them for credentials continuously. CEO Herre Roelevink's view is simple: if a secret was public for a moment, treat it as copied, rotate it, and make sure the next one is blocked before it leaves your laptop.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "My repository is private. Do I still need secret scanning?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; private repositories are shared, cloned and connected to tools." }
    },
    {
      "@type": "Question",
      "name": "Is deleting the file with the key enough?",
      "acceptedAnswer": { "@type": "Answer", "text": "No; rotate the key first, then consider rewriting history." }
    },
    {
      "@type": "Question",
      "name": "Should I use GitHub secret scanning or Gitleaks?",
      "acceptedAnswer": { "@type": "Answer", "text": "Both; they cover different moments and patterns." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera manage secrets across many client projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "Managed secret stores per environment, automatic scanning and regular rotation." }
    },
    {
      "@type": "Question",
      "name": "Can leaked keys show up in search engines?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; treat any secret that was public as copied and rotate it." }
    }
  ]
}
</script>
