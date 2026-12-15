---
title: "Trunk-Based Development: How Teams Ship Faster by Integrating Small Changes Daily"
keywords: "trunk-based development, branching strategy, continuous integration, feature flags, short-lived branches"
buyer_stage: "Consideration"
target_persona: "Engineering Manager / Tech Lead Struggling With Long-Lived Branches and Painful Merges"
---

# Trunk-Based Development: How Teams Ship Faster by Integrating Small Changes Daily

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Trunk-Based Development: How Teams Ship Faster by Integrating Small Changes Daily",
  "description": "A practical guide to trunk-based development: what it is, how it enables continuous integration, what DORA research associates it with, short-lived feature branches versus direct commits, release branches, feature flags and branch by abstraction, code review without delays, fast automated tests, measuring adoption, distributed and offshore teams, moving away from GitFlow and common pitfalls.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-14",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/trunk-based-development"},
  "about": [{"@type": "Thing", "name": "Trunk-based development"}, {"@type": "Thing", "name": "Continuous integration"}, {"@type": "Thing", "name": "Feature flags"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Trunk Based Development", "url": "https://trunkbaseddevelopment.com/"},
    {"@type": "CreativeWork", "name": "Trunk Based Development: Feature Flags", "url": "https://trunkbaseddevelopment.com/feature-flags/"},
    {"@type": "CreativeWork", "name": "DORA: Trunk-based development", "url": "https://dora.dev/capabilities/trunk-based-development/"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Patterns for Managing Source Code Branches", "url": "https://martinfowler.com/articles/branching-patterns.html"}
  ]
}
</script>

A Dutch e-learning company has eight developers working on its platform. Each feature lives on its own branch for two to four weeks. Before every monthly release there is a "merge week" in which branches are combined, conflicts are resolved and testers discover that features which worked separately break each other. Releases slip, hotfixes have to be applied to several branches and developers dread the end of every month. The tech lead has read about trunk-based development and wonders whether it would work for them.

Trunk-based development is a branching model in which developers integrate small changes into a single shared branch at least daily. It sounds risky to teams used to long-lived branches, yet research by DORA associates it with higher delivery performance. This guide explains what it is, why it works and how to adopt it safely.

## Key Takeaways

- **Trunk-based development means collaborating on one branch**, the trunk or main, and avoiding long-lived development branches.
- **It is a required practice for continuous integration**, according to DORA, combined with fast automated tests that run after each commit.
- **DORA's analysis associates higher delivery performance** with three or fewer active branches, merging to trunk at least daily and no code freezes or integration phases.
- **Short-lived feature branches with pull requests are compatible** with trunk-based development, as long as they live for a short time.
- **Feature flags and branch by abstraction** let teams merge unfinished work safely.
- **Fast, synchronous code review and fast builds** are essential enablers.
- **Adoption is a habit change**: working in small batches requires practice and support.

## What Trunk-Based Development Is

The trunkbaseddevelopment.com site summarises it as a source-control branching model where developers collaborate on code in a single branch called trunk, and resist pressure to create other long-lived development branches by using documented techniques. As a result, they avoid merge hell and do not break the build.

Key points from the site:

- Teams can commit directly to trunk, typically very small teams, or use a pull request workflow, as long as feature branches are short-lived and the product of a single developer workstation, whether solo, paired or mob.
- Before pushing, developers run a full pre-integration build, compiling and running unit and integration tests.
- Release branches may be cut from trunk just in time and deleted after release, or teams release directly from trunk and fix forward.
- Teams use branch by abstraction for longer changes and feature flags in day-to-day development.

## Why It Matters: Continuous Integration

DORA describes trunk-based development as a required practice for continuous integration, which it defines as the combination of trunk-based development and a suite of fast automated tests that run after each commit to trunk, keeping the system always working. The purpose is to eliminate long integration and stabilisation phases by integrating small batches frequently. Trunkbaseddevelopment.com similarly calls it a key enabler of continuous integration and continuous delivery: when everyone commits to trunk multiple times a day, the codebase stays releasable on demand.

Long-lived branches undermine this. The longer a branch lives, the more it diverges, the harder the merge and the later problems are discovered. "Merge week" in our example is the predictable result.

## What the Research Says

DORA reports that its analysis of data from 2016 and 2017 shows teams achieve higher levels of software delivery and operational performance, measured as delivery speed, stability and availability, when they:

- Have three or fewer active branches in the application's code repository.
- Merge branches to trunk at least once a day.
- Do not have code freezes or integration phases.

These are useful targets for teams adopting the practice, and easy to measure.

## Short-Lived Branches and Pull Requests

Trunk-based development does not forbid branches or pull requests. Trunkbaseddevelopment.com explains that, depending on team size and commit rate, short-lived feature branches are used for code review and CI checks before commits land in trunk. The key is duration: a branch that lives for hours or a day or two is fine; a branch that lives for weeks is not.

| Practice | Long-lived feature branches | Trunk-based development |
|---|---|---|
| Branch lifetime | Weeks | Hours to a day or two |
| Integration | At the end, in large merges | Continuously, in small changes |
| Unfinished work | Hidden on the branch | Merged behind flags or abstractions |
| Conflicts | Large and frequent | Small and rare |
| Release readiness | After stabilisation | Trunk always releasable |

## Feature Flags: Merging Unfinished Work Safely

If changes merge daily, unfinished features end up in trunk. Feature flags solve this: code for a feature is merged but switched off until it is ready. Trunkbaseddevelopment.com describes feature flags as a time-honoured way to control the capabilities of an application, notes that Martin Fowler calls the technique feature toggles, and shows that flags can switch large components or small behaviours.

Good flag practice:

- Use flags for unfinished features, gradual rollouts and experiments.
- Keep flags short-lived and remove them once a feature is fully released; old flags become technical debt.
- Test both states of a flag where it matters.
- Manage flags centrally with clear ownership and naming.

## Branch by Abstraction

Some changes are too large to finish in a day, such as replacing a library or rewriting a subsystem. Branch by abstraction, recommended by trunkbaseddevelopment.com, handles this in trunk: introduce an abstraction around the part to be replaced, move callers to the abstraction, build the new implementation behind it, switch over and remove the old implementation. Each step is small and keeps trunk working.

## Code Review Without Delays

DORA lists heavy and asynchronous code review as common obstacles. When reviews take hours or days, developers batch up changes, reviews get larger, reviewers procrastinate and defects slip through. DORA recommends synchronous review, or at least prioritising reviews over other work, and notes that pair programming means code has already been reviewed by a second person.

Practical norms:

- Keep pull requests small, ideally reviewable in minutes.
- Review incoming pull requests before starting new work.
- Use pairing or mobbing for complex changes.
- Automate style and static checks so reviewers focus on design and logic.

## Fast Automated Tests

DORA stresses running automated tests before every commit and keeping the build and test process to a few minutes; if that seems hard, it probably points to architectural improvements. If the trunk build breaks, developers must fix it immediately or revert. A slow or flaky test suite makes trunk-based development painful, so investing in test speed and reliability is often the first step.

## Release Strategies

Trunk-based development supports several release approaches:

- **Release from trunk**: every green build is a release candidate; fix forward.
- **Release branches cut just in time**: a branch is created shortly before release for hardening and deleted afterwards; fixes are made in trunk and cherry-picked.
- **Continuous deployment**: every merge to trunk goes to production automatically, with feature flags controlling exposure.

Teams moving from monthly releases often start with release branches and progress to releasing from trunk as confidence grows.

## Moving Away From GitFlow

Trunkbaseddevelopment.com explicitly recommends trunk-based development over GitFlow and other models with multiple long-running branches. GitFlow's develop, release and hotfix branches add process and delay integration. Martin Fowler's article on branching patterns discusses the trade-offs of various patterns in depth, including the cost of integration delays.

A gradual migration:

1. Shorten branch lifetimes to a few days, then to a day.
2. Introduce feature flags for work that spans more than a day.
3. Speed up the build and fix flaky tests.
4. Agree on review norms.
5. Retire the develop branch and merge directly to main.
6. Cut release branches just in time, or release from trunk.

## Database Changes in Trunk

Merging daily means database schema changes also reach trunk in small steps, often while the previous application version is still running in production. Destructive changes, such as renaming or dropping a column, break the running version. The expand and contract approach fits trunk-based development well:

1. Add the new structure alongside the old one and deploy code that writes to both.
2. Migrate existing data in the background.
3. Switch reads to the new structure, possibly behind a feature flag.
4. Remove the old structure in a later change once nothing uses it.

Each step is a small, safe change that keeps trunk releasable, and versioned migration tooling makes the order explicit.

## Hotfixes Without Branch Chaos

With long-lived branches, a production bug often has to be fixed on several branches. With trunk-based development, the fix is made in trunk first and, if a release branch is in use, cherry-picked to it. Teams that release from trunk simply release the fix as the next version, or switch off the faulty feature with its flag while the fix is prepared. Trunkbaseddevelopment.com notes that teams releasing from trunk choose a fix-forward strategy for bugs. Either way, the fix exists in one place and cannot be lost in a later merge.

## Scaling to Many Developers

Trunkbaseddevelopment.com distinguishes small-team trunk-based development from scaled trunk-based development, where short-lived feature branches and pull requests are used for review and CI before commits land, and notes that very large setups use merge or patch queues. A merge queue tests each change against the latest trunk, including the changes queued ahead of it, before merging, so trunk stays green even with many merges per hour. Combined with path-based builds in large repositories, this lets dozens or hundreds of developers integrate continuously.

## Managing Feature Flags Over Time

Flags are essential to trunk-based development, but they accumulate. Without discipline, code fills with conditions nobody dares to remove. Practical rules:

- Give every flag an owner and an expected removal date when it is created.
- Distinguish release flags, which are temporary, from operational or permission flags, which may be long-lived.
- Review flags regularly and create removal tasks as part of finishing a feature.
- Avoid nesting flags and keep flag checks at clear entry points rather than scattered through the code.
- Log flag states in production so incidents can be correlated with flag changes.

Treating flag removal as part of the definition of done keeps the benefit without the long-term cost.

## Getting Started in One Team

DORA recommends building a core group of advocates and mentors and moving one team first, because many developers find it hard to imagine working this way. Start with a team that has a reasonably fast build, agree on a maximum branch lifetime and review norms for a trial period of a few weeks, measure active branches and merge frequency before and after, and share the results. Visible success in one team persuades others more effectively than any policy.

## Measuring Adoption

DORA suggests measuring the number of active branches with a goal of three or fewer, code freeze periods and their duration, and how often branches are merged to trunk. Add measures such as average pull request size, review waiting time and build duration. Make these visible to the team to track progress.

## Distributed and Offshore Teams

Teams spread across locations and time zones, such as a product owner in Amsterdam and developers in Ho Chi Minh City, can practise trunk-based development, but need adjustments. Synchronous review across time zones is harder, so teams typically pair reviewers within the same time zone, keep pull requests small enough to review quickly and use overlapping working hours for complex changes. Clear flag conventions and good automated tests matter even more when colleagues cannot quickly ask each other questions.

## Common Objections

- **"Our features take weeks."** Split them into small, independently mergeable steps behind flags.
- **"Trunk will be broken all the time."** Fast pre-merge tests and the rule to fix or revert immediately keep it green.
- **"We need stable releases."** Release branches cut just in time, or flags, provide stability without long-lived development branches.
- **"Our reviews take too long."** That is a problem to solve, not a reason to batch changes.
- **"Our tests are too slow."** Speeding them up benefits every branching model.

## A Worked Example: Ending Merge Week

Return to the e-learning company. The team first reduces build time from twenty-five to eight minutes by parallelising tests and fixing flaky ones. It introduces a feature flag service and agrees that branches live at most two days and that reviews come before new work. Large changes, such as a new video player, are built behind an abstraction and a flag. The develop branch is retired, and release branches are cut from main two days before each release. Within three months, active branches drop to a handful, merge week disappears and the team moves from monthly to weekly releases, with unfinished features hidden behind flags.

## Common Mistakes

- Calling it trunk-based development while branches still live for weeks.
- Merging unfinished features without flags.
- Leaving feature flags in the code long after release.
- Keeping slow, flaky test suites.
- Requiring multiple asynchronous approvals for every small change.
- Not fixing or reverting broken trunk builds immediately.
- Switching all teams at once without coaching.

## How Manifera Helps Teams Deliver Continuously

Manifera works with trunk-based development, continuous integration and feature flags in the products we build, and helps client teams adopt these practices: shortening branch lifetimes, speeding up test suites, introducing feature flag management and setting up CI/CD pipelines across distributed teams. Our engineers in Ho Chi Minh City work this way daily, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [offshore software development services](https://www.manifera.com/services/offshore-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Tech lead) Can we still use pull requests?

Yes. Trunk-based development allows short-lived branches with pull requests, as long as they are merged within hours or a day or two.

### (Scenario: Developer) How do I merge a feature that is not finished?

Hide it behind a feature flag, or use branch by abstraction for larger changes, so trunk stays releasable.

### (Scenario: Engineering manager) What should we measure?

Active branches, merge frequency, code freeze periods, pull request size, review waiting time and build duration.

### (Scenario: QA lead) Will quality suffer without a stabilisation phase?

Not if automated tests are fast and reliable and broken builds are fixed immediately. Smaller changes are easier to test and review.

### (Scenario: CTO) Does it work with offshore teams?

Yes, with small pull requests, reviewers in the same time zone, overlapping hours for complex work and strong automated tests.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Tech lead) Can we still use pull requests?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with short-lived branches."}},
    {"@type": "Question", "name": "(Scenario: Developer) How do I merge a feature that is not finished?", "acceptedAnswer": {"@type": "Answer", "text": "Use feature flags or branch by abstraction."}},
    {"@type": "Question", "name": "(Scenario: Engineering manager) What should we measure?", "acceptedAnswer": {"@type": "Answer", "text": "Active branches, merge frequency, freezes, PR size, review time, build time."}},
    {"@type": "Question", "name": "(Scenario: QA lead) Will quality suffer without a stabilisation phase?", "acceptedAnswer": {"@type": "Answer", "text": "Not with fast, reliable tests and immediate fixes."}},
    {"@type": "Question", "name": "(Scenario: CTO) Does it work with offshore teams?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with small PRs and same-time-zone reviewers."}}
  ]
}
</script>
