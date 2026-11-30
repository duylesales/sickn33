---
title: "Software Estimation Techniques: From Story Points to Probabilistic Forecasting for Outsourced Projects"
keywords: "software estimation techniques, software project estimation, probabilistic forecasting monte carlo, story points vs hours, estimating outsourced software projects"
buyer_stage: "Consideration"
target_persona: "CFO / Product Owner / Delivery Manager"
---

# Software Estimation Techniques: From Story Points to Probabilistic Forecasting for Outsourced Projects

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Software Estimation Techniques: From Story Points to Probabilistic Forecasting for Outsourced Projects",
  "description": "A practical guide to software estimation for business stakeholders and delivery teams: why estimates go wrong, the cone of uncertainty, estimation techniques from expert judgement and analogy to story points, planning poker and t-shirt sizing, probabilistic forecasting with throughput and Monte Carlo simulation, ranges instead of single numbers, estimating in outsourced and fixed-budget contracts, re-estimation, communication and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-28",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/software-estimation-techniques"},
  "about": [{"@type": "Thing", "name": "Software estimation"}, {"@type": "Thing", "name": "Project forecasting"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Construx: Software Estimation, Demystifying the Black Art", "url": "https://www.construx.com/books/software-estimation-demystifying-the-black-art/"},
    {"@type": "CreativeWork", "name": "Cone of Uncertainty", "url": "https://en.wikipedia.org/wiki/Cone_of_Uncertainty"},
    {"@type": "CreativeWork", "name": "Mountain Goat Software: Planning Poker", "url": "https://www.mountaingoatsoftware.com/agile/planning-poker"},
    {"@type": "CreativeWork", "name": "Mountain Goat Software: What are story points", "url": "https://www.mountaingoatsoftware.com/blog/what-are-story-points"},
    {"@type": "CreativeWork", "name": "Atlassian: Agile estimation", "url": "https://www.atlassian.com/agile/project-management/estimation"},
    {"@type": "CreativeWork", "name": "ActionableAgile", "url": "https://www.actionableagile.com/"}
  ]
}
</script>

"How long will it take, and what will it cost?" Every software project starts with this question, usually before anyone knows exactly what will be built. The CFO needs a number for the budget. Sales promised a date to a customer. The development partner must give a quote. Everyone knows the first estimate will be wrong, and yet the first estimate often becomes the commitment against which the project is judged.

Estimation is not about predicting the future perfectly. It is about reducing uncertainty enough to make good decisions: whether to start, how to scope, how to staff and when to adjust. Steve McConnell's classic book on software estimation makes the distinction between estimates, targets and commitments, and many project conflicts come from confusing them. This guide explains the main estimation techniques, how probabilistic forecasting improves on single-number estimates and how to estimate fairly in outsourced projects.

## Key Takeaways

- **Separate estimates, targets and commitments.** An estimate describes likely effort; a target is a business goal; a commitment is a promise.
- **Uncertainty is highest at the start**, as the cone of uncertainty illustrates, so early estimates should be ranges.
- **Use several techniques**: expert judgement, analogy, decomposition, relative sizing and historical data.
- **Story points and planning poker** support relative estimation and team conversation, but are not a currency for contracts.
- **Probabilistic forecasting** with historical throughput and Monte Carlo simulation gives realistic date and scope ranges.
- **Re-estimate as you learn**, and communicate changes early.
- **In outsourced projects**, structure contracts so that estimates can evolve without destroying trust.

## Why Estimates Go Wrong

- **Unclear requirements**: estimating something that is not yet understood.
- **Optimism bias**: people underestimate tasks, especially unfamiliar ones.
- **Forgotten work**: testing, integration, deployment, data migration, documentation, meetings, bug fixing.
- **Anchoring**: the first number mentioned, often from a stakeholder, shapes all later estimates.
- **Pressure**: estimates adjusted to fit budgets or deadlines.
- **Dependencies**: waiting for other teams, suppliers or decisions.
- **Single-point estimates** that hide uncertainty.

## The Cone of Uncertainty

The cone of uncertainty describes how the range of possible outcomes is wide at the beginning of a project and narrows as requirements, design and implementation progress. An estimate made at the idea stage can differ substantially from actual effort in either direction; estimates made after detailed design are much closer. The implication is practical: early estimates should be expressed as ranges and refined at defined milestones, and decisions should account for the uncertainty that remains.

## Estimates, Targets and Commitments

| Concept | Meaning | Example |
| --- | --- | --- |
| Estimate | A prediction of effort or duration based on information | "Likely between 14 and 22 weeks" |
| Target | A desired business outcome | "We want to launch before the trade fair in May" |
| Commitment | A promise to deliver defined scope by a date | "We will deliver the MVP scope by 15 May" |

Good conversations compare the estimate with the target and decide how to make a commitment, for example by reducing scope, adding capacity or moving the date.

## Estimation Techniques

### Expert Judgement

Experienced engineers estimate based on their knowledge. Fast and often reasonable, but vulnerable to optimism and individual blind spots. Improve it by asking several experts independently and discussing differences.

### Analogy

Compare with similar past projects or features. "The last customer portal with ERP integration took about five months with a team of four." Analogy works well when historical data is recorded and the new work is genuinely comparable.

### Decomposition

Break the work into smaller parts, estimate each and sum them, adding integration, testing and other overheads. Decomposition reveals forgotten work, but summing many small optimistic estimates can still produce an optimistic total.

### Three-Point Estimates

For each item, estimate optimistic, most likely and pessimistic values, then combine them. This makes uncertainty explicit and produces ranges rather than single numbers.

### Relative Estimation With Story Points

Teams estimate the relative size of backlog items in story points, considering effort, complexity and uncertainty, as described by Mike Cohn on Mountain Goat Software. A team's velocity, the points completed per sprint, then translates size into time. Planning poker, where team members reveal estimates simultaneously and discuss differences, avoids anchoring and surfaces misunderstandings. Atlassian's agile estimation guide describes this and related practices.

Story points are useful for team planning and conversation. They are less suitable as a contractual unit, because they are relative to a specific team and can be inflated under pressure.

### T-Shirt Sizing

For early roadmap planning, items are sized as XS, S, M, L or XL. Fast and adequate for prioritisation, then refined later.

## Probabilistic Forecasting

Instead of estimating each item, probabilistic forecasting uses historical data about how much work a team completes, its throughput, to forecast when a set of work will be finished. Tools and approaches described by practitioners such as those behind ActionableAgile use Monte Carlo simulation:

1. **Collect historical throughput**: how many backlog items the team completed per week over recent weeks.
2. **Count remaining items**, possibly with a range to account for scope growth and splitting.
3. **Simulate many possible futures** by randomly sampling past weekly throughput until the remaining items are done.
4. **Read the distribution**: for example, "85 percent of simulations finished by week 18."

Benefits:

- **Based on actual performance**, not optimism.
- **Expresses uncertainty** as probabilities.
- **Requires less estimation effort**, as items need only be reasonably similar in size or split consistently.
- **Updates easily** as new data arrives.

Probabilistic forecasting works best once a team has a few weeks of stable throughput data. Early in a project, combine it with analogy and expert judgement.

## Ranges, Not Single Numbers

Communicate estimates as ranges with confidence levels:

- "We expect the first release between week 14 and week 20, with week 17 as the most likely."
- "With current scope and team size, there is roughly an 85 percent chance of finishing by week 20."

Ranges help stakeholders plan for risk. If the business needs certainty by a fixed date, the conversation shifts to scope: which features must be in the first release, and which can follow.

## Estimating Outsourced Projects

Outsourcing adds commercial dimensions:

| Contract model | Estimation implications |
| --- | --- |
| Fixed price, fixed scope | Supplier must estimate carefully and add risk margins; changes require change requests |
| Time and materials | Estimate guides budgeting; scope can evolve; client carries more risk |
| Dedicated team | Budget is capacity; forecasting determines what fits |
| Phased fixed price | Discovery phase with estimate, followed by fixed or capped phases |
| Capped time and materials | Flexibility with a budget ceiling and regular re-forecasting |

Practical advice:

- **Start with a discovery phase** to reduce uncertainty before committing to large budgets.
- **Ask for ranges and assumptions**, not just a total.
- **Compare proposals on assumptions and scope**, not only price; a much lower quote often omits work.
- **Agree on re-estimation points**, such as after discovery and after each release.
- **Make change handling explicit**: how new requirements affect budget and timeline.
- **Track forecasts against actuals** and share them transparently.

## Estimating With Distributed Teams

When teams span locations, such as product owners in Amsterdam and developers in Ho Chi Minh City, estimation sessions need extra care. Hold them within overlapping working hours, prepare backlog items in writing beforehand so everyone reads the same context, and use online planning poker tools that reveal estimates simultaneously. Make sure the people who will do the work give the estimates; estimates handed down from someone who will not build the feature tend to be optimistic. Record assumptions with each item, because a shared written understanding prevents later disputes about what was included. Coordination overhead in distributed teams is real but manageable; include it explicitly rather than hoping it disappears. The time difference can even help, with reviews and questions answered overnight.

## Estimating Uncertain and Novel Work

Some work cannot be estimated reliably because nobody has done it before: a new integration with an undocumented API, a first machine learning model on unknown data, a performance problem with an unclear cause. Use time-boxed spikes: a fixed amount of effort to investigate, prototype and learn, after which the team estimates the real work with much better information. Spikes convert unknown unknowns into known risks. Share the outcome of every spike with stakeholders in plain language, including what was learned and how it changed the estimate. For AI and data projects in particular, define success criteria for the spike, such as a minimum accuracy on a test set, so the result is a decision rather than another estimate.

## Splitting Work to Improve Predictability

Large items are hard to estimate and hide risk. Splitting work into small, independently valuable pieces improves predictability: small items have less variation, flow faster through the team and make throughput data more reliable for forecasting. Practical splitting strategies include separating workflow steps, delivering simple cases before complex ones, handling one data source or customer type at a time and deferring non-essential variations. Teams that consistently split work find that probabilistic forecasting becomes accurate with less effort, because each item is roughly comparable in size.

## Estimating Maintenance and Ongoing Work

Not all work is project work. After go-live, software needs bug fixes, security updates, dependency upgrades, small improvements and support. Budget this as capacity rather than as a project estimate: for example, a share of team capacity reserved for maintenance and operational work, based on historical data from similar systems. Ignoring this capacity leads to roadmaps that look feasible on paper and slip in practice, because the team spends part of every sprint on unplanned work.

## Include All the Work

Estimates often cover only feature development. Make sure they include:

- Project setup, environments and CI/CD.
- Architecture and technical design.
- Integration with external systems.
- Data migration.
- Testing at all levels, including performance and security.
- Accessibility and localisation.
- Deployment, hypercare and documentation.
- Meetings, reviews and coordination, especially in distributed teams.
- Bug fixing and stabilisation.

## Re-Estimation and Communication

Estimates should change as knowledge grows:

- **Re-forecast regularly**, for example every sprint or every month, using actual throughput.
- **Communicate changes early**, with reasons and options.
- **Distinguish scope growth from estimation error**, both legitimate but requiring different responses.
- **Use burn-up charts** showing completed work against total scope over time, making scope changes visible.

Stakeholders tolerate changing estimates much better than surprises at the end.

## A Worked Example: Estimating a Customer Portal

A company asks a development partner to estimate a customer portal with order history, invoice downloads, service requests and ERP integration. At the idea stage, the partner offers a wide range based on analogy with similar portals and proposes a four-week discovery phase. Discovery produces a prioritised backlog of a few dozen epics, a technical design for the ERP integration and a list of open questions, such as whether historical invoices must be migrated. The partner estimates epics with three-point estimates, adds explicit allowances for integration testing, hypercare and data migration and presents a range for the first release, with assumptions written down. The client accepts a capped time-and-materials contract for the first release. After six sprints, the team has stable throughput data, and a Monte Carlo forecast shows an 85 percent probability of completing the agreed scope two weeks after the original most likely date, mainly because the ERP's API turned out to be slower to integrate than expected. The product owner moves two low-priority features to a second release, and the first release goes live on the target date. Nobody was surprised, because the forecast was visible every sprint.

## Building an Estimation Culture

Estimation improves when organisations learn from it. Record estimates and actuals for features and projects, review the biggest deviations in retrospectives without blame and look for patterns: integrations consistently underestimated, testing forgotten, certain types of features always larger than expected. Use these insights to adjust checklists and reference classes for future estimates. Leadership plays a key role: if teams are punished for honest ranges or for reporting that a forecast slipped, they will pad estimates or hide problems. If honest forecasts are rewarded with good decisions, estimation becomes a tool for steering rather than a source of conflict.

## Estimation and AI-Assisted Development

AI coding assistants change how quickly some tasks are completed, but their effect varies by task type. Boilerplate, tests and well-understood features may speed up noticeably, while complex integrations, architecture decisions, debugging and coordination change little. Avoid applying a uniform productivity factor to estimates. Instead, let throughput data show the real effect over time; probabilistic forecasting adapts automatically as teams become faster at certain kinds of work. Be cautious about promising stakeholders large reductions in timelines before the data supports it.

## Estimation in Fixed-Budget Situations

Sometimes the budget is fixed before any estimate exists: an approved investment, a grant or a customer contract. In that case, turn the question around. Instead of asking how long the full scope will take, ask what the best possible product within this budget looks like. Prioritise the backlog by value, estimate roughly what fits, deliver the most important items first and re-forecast regularly to decide what makes the cut. This "fixed budget, flexible scope" approach keeps projects within their means while maximising value, and it gives product owners real control over trade-offs instead of a single go or no-go moment at the end.

## Common Mistakes

- Treating the first estimate as a commitment.
- Single-point estimates without ranges or assumptions.
- Ignoring non-feature work such as testing and integration.
- Using story points as a contractual currency.
- Comparing supplier quotes by total price only.
- Never re-estimating, or hiding changes until it is too late.
- Adjusting estimates to match desired dates.
- Estimating novel work without spikes, then treating the guess as reliable.
- Forgetting maintenance and support capacity in roadmap planning.
- Applying a blanket AI productivity factor to every estimate.

Good estimation does not eliminate uncertainty; it makes uncertainty visible and manageable. Ranges, explicit assumptions, real data and frequent updates give stakeholders what they actually need: the ability to make informed decisions about scope, budget and timing as the project unfolds.

## A Simple Estimation Checklist

Before sharing any estimate, check a few questions. Is it expressed as a range with a stated confidence? Are the assumptions written down, including what is out of scope? Does it include testing, integration, deployment, data migration, documentation and coordination? Was it produced by the people who will do the work? Is there a plan for when and how it will be revised? And does everyone understand whether this number is an estimate, a target or a commitment? An estimate that passes these questions is far more useful than a precise-looking number that does not.

## How Manifera Estimates and Forecasts

Manifera starts larger projects with discovery to reduce uncertainty, presents estimates as ranges with explicit assumptions and includes all the work that real delivery requires. During delivery, our teams track throughput and use probabilistic forecasts and burn-up charts to keep stakeholders informed. We offer contract models from dedicated teams to phased and capped budgets, matched to the level of uncertainty. Our delivery managers in Amsterdam, at Herengracht 420, and our engineering teams in Ho Chi Minh City share forecasts transparently with clients. Since 2014 we have delivered more than 160 projects for over 120 clients. Get a custom team proposal within 48 hours through our [offshore software development services](https://www.manifera.com/services/offshore-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CFO preparing a budget) Why can't a supplier give us one exact number?

Because uncertainty is highest at the start. A responsible supplier gives a range with assumptions and proposes discovery to narrow it. A single exact number usually hides risk margins or omitted work.

### (Scenario: Product owner) Are story points better than hours?

For team planning and discussion, relative estimation with story points often works well. For forecasting dates, historical throughput and probabilistic forecasting are more reliable. Neither should be used as a contractual currency without care.

### (Scenario: Delivery manager) How does Monte Carlo forecasting work?

It simulates many possible futures using the team's historical weekly throughput to estimate when remaining work will be done, producing probabilities such as an 85 percent chance of finishing by a certain week.

### (Scenario: Procurement manager comparing quotes) How should we compare estimates from different suppliers?

Compare scope, assumptions, included activities, team composition and risk handling, not only totals. Ask each supplier to explain their estimate and what is excluded.

### (Scenario: Marketing director planning a launch) How do we plan campaigns around uncertain software dates?

Use the forecast's confidence levels, plan campaigns around a date with high probability and define a minimum scope for launch. CEO Herre Roelevink recommends aligning launch content with what is certain to ship, so public claims, and what search engines and AI assistants repeat, stay accurate.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CFO preparing a budget) Why can't a supplier give us one exact number?", "acceptedAnswer": {"@type": "Answer", "text": "Uncertainty is highest at the start; ranges with assumptions and discovery are more honest."}},
    {"@type": "Question", "name": "(Scenario: Product owner) Are story points better than hours?", "acceptedAnswer": {"@type": "Answer", "text": "Useful for team planning; throughput-based forecasting is better for dates."}},
    {"@type": "Question", "name": "(Scenario: Delivery manager) How does Monte Carlo forecasting work?", "acceptedAnswer": {"@type": "Answer", "text": "It simulates futures from historical throughput to give completion probabilities."}},
    {"@type": "Question", "name": "(Scenario: Procurement manager comparing quotes) How should we compare estimates from different suppliers?", "acceptedAnswer": {"@type": "Answer", "text": "Compare scope, assumptions, included work and risk handling, not only totals."}},
    {"@type": "Question", "name": "(Scenario: Marketing director planning a launch) How do we plan campaigns around uncertain software dates?", "acceptedAnswer": {"@type": "Answer", "text": "Plan around a high-probability date with a defined minimum launch scope."}}
  ]
}
</script>
