---
Title: "GitHub Actions Security: Hardening CI/CD for AI-Built Apps"
Keywords: github actions security, pin github actions to commit sha, github_token permissions, pull_request_target security, github actions oidc, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# GitHub Actions Security: Hardening CI/CD for AI-Built Apps

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "GitHub Actions Security: Hardening CI/CD for AI-Built Apps",
  "description": "A practical guide to GitHub Actions security for founders whose apps were built with Lovable, Bolt, v0 or Cursor: lessons from the tj-actions/changed-files compromise, pinning actions, restricting GITHUB_TOKEN permissions, avoiding script injection and risky pull_request_target workflows, OIDC instead of long-lived secrets and protecting workflow files.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-24",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/github-actions-security" },
  "citation": [
    { "@type": "CreativeWork", "name": "GitHub Docs: Secure use reference for GitHub Actions", "url": "https://docs.github.com/en/actions/reference/security/secure-use" },
    { "@type": "CreativeWork", "name": "GitHub Docs: Authenticate with GITHUB_TOKEN", "url": "https://docs.github.com/en/actions/tutorials/authenticate-with-github_token" },
    { "@type": "CreativeWork", "name": "GitHub Docs: OpenID Connect", "url": "https://docs.github.com/en/actions/concepts/security/openid-connect" },
    { "@type": "CreativeWork", "name": "NVD: CVE-2025-30066 (tj-actions/changed-files)", "url": "https://nvd.nist.gov/vuln/detail/cve-2025-30066" },
    { "@type": "CreativeWork", "name": "GitHub Docs: Secret scanning partner program", "url": "https://docs.github.com/en/code-security/tutorials/secret-scanning-partner-program" }
  ]
}
</script>

GitHub Actions security rarely gets attention in AI-built projects, yet the CI/CD pipeline often holds the most powerful credentials a startup has. When you move a Lovable, Bolt or v0 project into GitHub, or let Cursor set up "a deploy workflow", you typically end up with YAML files that build, test and deploy your app, with secrets for Supabase, Vercel, Stripe, cloud providers or app stores. Those workflows run third-party code, react to events from outside contributors and can push to your main branch. If an attacker controls any part of that chain, they may control your production environment.

This is not theoretical. In March 2025, the popular `tj-actions/changed-files` action was compromised, tracked as CVE-2025-30066: malicious code was added and existing version tags were pointed at it, so workflows referencing those tags printed their CI secrets into build logs. Thousands of repositories used the action. This guide explains the main risks and the practical hardening steps GitHub itself recommends.

## Key Takeaways

- **Third-party actions run with access to your workflow's secrets and token.** Treat them as dependencies with supply chain risk.
- **Pin actions to a full-length commit SHA**, or use GitHub's workflow dependency lockfiles where available, instead of mutable tags.
- **Restrict `GITHUB_TOKEN` permissions** to the minimum each workflow needs.
- **Never interpolate untrusted input directly into shell scripts**; use intermediate environment variables.
- **Avoid `pull_request_target` and `workflow_run` with untrusted code checkout.**
- **Use OIDC for cloud deployments** instead of long-lived secrets, and protect workflow files with CODEOWNERS.

## Why CI/CD Is an Attractive Target

A workflow run typically has:

- **Secrets**: API keys for your database, hosting, payment provider and cloud accounts.
- **A `GITHUB_TOKEN`**: an automatically created token that can read, and sometimes write, your repository.
- **Network access** to your production systems.
- **Third-party code**: every `uses:` line pulls in code written by someone else.

An attacker who can run code in your workflow can steal secrets, push malicious changes, publish packages or deploy altered versions of your app. For an AI-built app, where the founder may not read workflow files closely, such changes can go unnoticed for a long time.

## Pin Actions to Immutable References

Most workflows reference actions by tag, such as `actions/checkout@v4`. Tags can be moved. That is exactly how the tj-actions compromise spread: tags that thousands of workflows trusted were changed to point to malicious code.

GitHub's secure use guidance describes the stronger options:

- **Workflow dependency lockfiles**, where available, lock every action your workflows depend on, including transitive dependencies, and verify each source repository at run time. GitHub describes this as the strongest protection available.
- **Pinning to a full-length commit SHA**, for repositories that cannot use a lockfile. GitHub explains that this mitigates the risk of a bad actor adding a backdoor, because they would need to generate a SHA-1 collision for a valid Git object payload. Verify that the SHA comes from the action's own repository, not a fork.

Pinning means updates no longer happen automatically. GitHub recommends Dependabot version updates to keep action references current, so you review each update as a pull request.

## Restrict GITHUB_TOKEN Permissions

Every workflow run gets a `GITHUB_TOKEN`. GitHub's documentation notes that an action can access this token through the `github.token` context even if the workflow does not pass it explicitly. If the token has broad write permissions, any action in the workflow can use them.

Good practice:

- Set the repository or organisation default to read-only permissions.
- Declare `permissions:` explicitly in each workflow or job, granting only what is needed, such as `contents: read` for tests or `pull-requests: write` for a bot that comments.
- Give deployment jobs their own permissions, separate from test jobs.

```yaml
permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@<full-commit-sha>
      - run: npm ci && npm test
```

## Avoid Script Injection

Workflows often use event data, such as a pull request title, branch name or issue body, in `run:` steps. If that data is inserted directly with `${{ ... }}` into a shell script, an attacker can craft a title that contains shell commands.

GitHub's guidance recommends two approaches:

- **Use an action** that receives the value as an argument, rather than an inline script.
- **For inline scripts, set the value as an intermediate environment variable** and reference the variable in the script, so the shell treats it as data.

```yaml
- name: Check PR title
  env:
    TITLE: ${{ github.event.pull_request.title }}
  run: |
    if [[ "$TITLE" =~ ^feat ]]; then echo "Feature PR"; fi
```

AI tools frequently generate the unsafe form, because it is shorter.

## Be Careful With pull_request_target and workflow_run

GitHub's documentation explains that `pull_request_target` and `workflow_run` workflows are privileged: they share the cache of the main branch with other privileged triggers and may have repository write access and access to secrets. When combined with checking out code from an untrusted pull request, they expose the repository to compromise, and such vulnerabilities can be exploited to take over a repository.

Recommendations:

- Avoid `pull_request_target` unless you truly need it, such as for labelling or commenting on pull requests from forks without running their code.
- Never check out and run code from untrusted pull requests in these privileged workflows.
- Treat artifacts from other workflows with caution in `workflow_run`.
- Enable code scanning for GitHub Actions workflows, which GitHub notes can detect potentially vulnerable workflows.

## Use OIDC Instead of Long-Lived Cloud Secrets

Deploying to AWS, Azure, Google Cloud or other providers usually involves storing access keys as GitHub secrets. Those keys live forever until rotated and can be stolen from logs or compromised actions.

GitHub's OpenID Connect support lets workflows exchange short-lived tokens directly with your cloud provider. GitHub lists the benefits: no cloud secrets duplicated as long-lived GitHub secrets, more granular control over which workflows can access which resources and automatic token expiry. Configure the trust on the cloud provider so only specific repositories, branches or environments can obtain tokens.

For services without OIDC support, such as some hosting platforms or APIs, use deployment tokens with the narrowest scope available and rotate them periodically.

## Protect Secrets and Environments

- **Use environments** for production deployments, with required reviewers, so a deployment waits for approval.
- **Store production secrets at environment level**, not repository level, so only approved deployment jobs can read them.
- **Never print secrets**, and be aware that some tools log environment variables in debug mode.
- **Rotate secrets** after any suspected exposure, including after the disclosure of a compromised action you used.

## Protect Workflow Files Themselves

Workflow files are code with powerful privileges. GitHub suggests using CODEOWNERS for the `.github/workflows` directory, so changes require review from designated owners. Combine this with branch protection on your main branch and required reviews for pull requests.

## What to Do If an Action You Use Is Compromised

When a compromise like CVE-2025-30066 is disclosed:

1. Check whether any workflow referenced the affected action and versions during the affected period.
2. Review workflow logs from that period for leaked secrets; delete logs if secrets appear in them.
3. Rotate every secret the affected workflows could access.
4. Pin to a verified safe commit or replace the action.
5. Review recent commits, releases and deployments for unexpected changes.

## Self-Hosted Runners Need Extra Care

Some teams use self-hosted runners to save costs or reach internal systems. GitHub's documentation treats them as a higher-risk setup, because a malicious workflow run can affect the machine itself and anything it can reach. For a startup, the simplest rule is to use GitHub-hosted runners unless you have a specific need. If you do use self-hosted runners, never attach them to public repositories, run each job in a fresh, isolated environment where possible, keep the machines patched and limit their network access to what deployments actually require.

## Reviewing AI-Generated Workflow Changes

AI coding tools increasingly edit workflow files on request: "add a deploy step", "cache dependencies", "run tests on every PR". Treat these changes like any other security-relevant change. Before merging, check that new actions are pinned, that permissions did not quietly expand, that no secrets are echoed or passed to steps that do not need them and that triggers did not change from `pull_request` to `pull_request_target`. A two-minute review of a YAML diff can prevent a compromise that would take days to clean up.

## Secret Scanning and Leaked Credentials

Workflows are only one place where secrets leak. AI-built projects often contain keys committed by accident: a `.env` file pushed in an early commit, a Supabase service role key pasted into a config file or a Stripe secret key in a test script. Once in Git history, deleting the file does not remove the secret.

GitHub offers secret scanning, which detects known credential formats in repositories, and its partner program lets supported providers be notified when their tokens are exposed publicly, so they can revoke them. Practical steps:

- Enable secret scanning and push protection on your repositories where available, so pushes containing recognised secrets are blocked.
- Scan the full history once, not just the latest commit.
- Rotate any secret that was ever committed, even if the repository is private.
- Keep `.env` files in `.gitignore` and provide a `.env.example` with placeholder values.

## Monitoring Workflow Activity

Hardening reduces risk, but you also want to notice when something unusual happens. Review the Actions tab regularly for workflows you do not recognise, unexpected runs on branches nobody is working on and runs that suddenly take much longer than usual. Check your organisation's audit log for changes to secrets, environments and workflow permissions. Subscribe to security advisories for the actions you depend on, and to GitHub's own changelog for new security features such as dependency locking. For a small team, a monthly fifteen-minute review is enough to catch most surprises early.

## A Hardening Checklist

- Default `GITHUB_TOKEN` permissions set to read-only.
- Explicit `permissions:` in every workflow.
- All third-party actions pinned by commit SHA or locked, with Dependabot updates.
- No direct interpolation of untrusted input in `run:` steps.
- No privileged triggers running untrusted code.
- OIDC for cloud deployments; scoped tokens elsewhere.
- Production secrets in protected environments with reviewers.
- CODEOWNERS and branch protection for workflow files.
- Code scanning enabled for workflows.

## Common Mistakes With GitHub Actions Security

- Referencing third-party actions by mutable tags.
- Leaving the default token with write access for every workflow.
- Using `${{ github.event... }}` directly in shell scripts.
- Running fork pull requests in `pull_request_target` with secrets.
- Storing cloud admin keys as repository secrets.
- Accepting AI-generated workflow changes without review.

## How LaunchStudio Helps

LaunchStudio reviews and hardens the CI/CD pipeline of your AI-built app: pinning actions and enabling Dependabot, restricting token permissions, fixing script injection risks, removing unsafe privileged triggers, moving deployments to OIDC or scoped tokens, setting up protected environments and adding CODEOWNERS and branch protection. Your deploys stay automatic without handing attackers the keys.

LaunchStudio is powered by Manifera, which has delivered more than 160 software projects with production CI/CD pipelines for clients in Europe and Asia. Visit us at Herengracht 420 in Amsterdam, or learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/). To secure your pipeline, [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: A Deploy Workflow With Admin Keys

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Eindhoven runs an IoT dashboard for small factories, built with Cursor and deployed to AWS and Supabase through GitHub Actions. The repository is public to attract contributors. The workflow, generated by an AI tool, uses actions by tag, runs on `pull_request_target` to "make previews work for forks", checks out the pull request code and has access to an AWS access key with administrator rights and the Supabase service role key.

The review shows that any outside contributor could open a pull request whose code would run with these secrets. The team switches previews to the safer `pull_request` trigger without secrets, pins all actions by commit SHA with Dependabot updates, sets read-only token defaults and explicit permissions, replaces the AWS key with OIDC limited to the main branch and a deployment role, moves the Supabase key to a protected production environment with required approval and adds CODEOWNERS for workflow files. All old keys are rotated.

**Result:** contributions remain open, but outside code can no longer reach production credentials.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: deploying from GitHub) Why should I pin GitHub Actions to a commit SHA?

Tags can be moved to malicious code, as happened with tj-actions/changed-files in CVE-2025-30066. A full commit SHA is immutable, so your workflow runs exactly the code you reviewed.

### (Scenario: setting up CI) What permissions should the GITHUB_TOKEN have?

The minimum needed. Set read-only defaults and grant specific permissions per workflow or job, because any action in the workflow can access the token.

### (Scenario: accepting outside contributions) Is pull_request_target dangerous?

It runs with elevated privileges and access to secrets. Combined with checking out untrusted pull request code, it can lead to repository takeover. Avoid it unless necessary and never run untrusted code in it.

### (Scenario: professionalising DevOps) How does Manifera set up secure CI/CD for clients?

Manifera's engineers build pipelines with pinned dependencies, least-privilege tokens, OIDC deployments and protected environments. LaunchStudio applies this to AI-built apps.

### (Scenario: deploying to AWS or Google Cloud) How does OIDC improve deployment security?

Workflows obtain short-lived tokens from the cloud provider instead of storing long-lived keys as secrets, with access limited to specific repositories, branches or environments.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why should I pin GitHub Actions to a commit SHA?",
      "acceptedAnswer": { "@type": "Answer", "text": "Tags can be moved to malicious code; commit SHAs are immutable." }
    },
    {
      "@type": "Question",
      "name": "What permissions should the GITHUB_TOKEN have?",
      "acceptedAnswer": { "@type": "Answer", "text": "The minimum needed, with read-only defaults." }
    },
    {
      "@type": "Question",
      "name": "Is pull_request_target dangerous?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes when combined with untrusted code checkout; avoid unless necessary." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera set up secure CI/CD for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Pinned dependencies, least-privilege tokens, OIDC and protected environments." }
    },
    {
      "@type": "Question",
      "name": "How does OIDC improve deployment security?",
      "acceptedAnswer": { "@type": "Answer", "text": "It replaces long-lived keys with short-lived, scoped tokens." }
    }
  ]
}
</script>
