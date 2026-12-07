---
Title: "Agile for Data Science Teams: A Practical Guide for Managers Leading Uncertain, Experimental Work"
Keywords: agile for data science teams, scrum for data science, kanban for machine learning teams, managing data science projects, data science project management, OnlyAIJobs
Buyer Stage: Consideration
Target Persona: C (Hiring manager or recruiter)
Content Format: Management Guide
---

# Agile for Data Science Teams: A Practical Guide for Managers Leading Uncertain, Experimental Work

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Agile for Data Science Teams: A Practical Guide for Managers Leading Uncertain, Experimental Work",
  "description": "A management guide to agile for data science teams: why software-style agile often struggles with data science, agile values applied to uncertain work, Scrum and Kanban adapted for ML, life cycle frameworks such as CRISP-DM, writing data science backlog items, timeboxed experiments, definitions of done for models, stakeholder management, MLOps and delivery metrics, hiring for agile teams, common anti-patterns and an implementation plan.",
  "author": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "publisher": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "datePublished": "2028-03-09",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://onlyaijobs.eu/blog/agile-for-data-science-teams"},
  "inLanguage": "en",
  "citation": [
    {"@type": "CreativeWork", "name": "Manifesto for Agile Software Development", "url": "https://agilemanifesto.org/"},
    {"@type": "CreativeWork", "name": "The Scrum Guide", "url": "https://www.scrumguides.org/scrum-guide.html"},
    {"@type": "CreativeWork", "name": "Kanban Guides", "url": "https://kanbanguides.org/"},
    {"@type": "CreativeWork", "name": "Atlassian: Agile", "url": "https://www.atlassian.com/agile"},
    {"@type": "CreativeWork", "name": "Atlassian: Kanban", "url": "https://www.atlassian.com/agile/kanban"},
    {"@type": "CreativeWork", "name": "Data Science Process Alliance", "url": "https://www.datascience-pm.com/"},
    {"@type": "CreativeWork", "name": "Google: Rules of Machine Learning", "url": "https://developers.google.com/machine-learning/guides/rules-of-ml"},
    {"@type": "CreativeWork", "name": "DORA", "url": "https://dora.dev/"},
    {"@type": "CreativeWork", "name": "MLflow documentation", "url": "https://mlflow.org/docs/latest/index.html"},
    {"@type": "CreativeWork", "name": "Regulation (EU) 2024/1689 (AI Act)", "url": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"}
  ],
  "mentions": [
    {"@type": "Organization", "name": "OnlyAIJobs"},
    {"@type": "Thing", "name": "Agile"},
    {"@type": "Thing", "name": "Scrum"},
    {"@type": "Thing", "name": "Kanban"},
    {"@type": "Thing", "name": "Data science project management"},
    {"@type": "Thing", "name": "MLOps"}
  ]
}
</script>

Many managers have tried to run a data science team like a software team, and many have been frustrated. Sprint commitments are missed because an experiment did not work. Story points make little sense for "find out whether this data can predict churn". Stakeholders expect a feature in two weeks, while the team is still discovering whether the problem is solvable. Data scientists feel micromanaged by ceremonies designed for different work, and managers feel they have no visibility into progress.

The answer is not to abandon agile. The values behind agile, collaboration, working results, responsiveness to change and continuous improvement, suit data science very well. The problem is copying practices designed for building known features onto work dominated by uncertainty and experimentation. Agile for data science teams works when it is adapted: timeboxed experiments instead of fixed deliverables, flow-based planning where appropriate, clear definitions of done for models and honest communication about uncertainty.

This guide is for hiring managers, team leads and managers of data science and ML teams. It explains why standard approaches struggle, how to adapt Scrum and Kanban, how to structure backlogs and experiments, how to define done for models, how to manage stakeholders, which metrics help, how to hire people who thrive in adaptive teams and which anti-patterns to avoid. It draws on the Agile Manifesto, the Scrum and Kanban guides, the Data Science Process Alliance, Google's Rules of Machine Learning and research on software delivery performance from DORA.

## Why Software-Style Agile Struggles With Data Science

Data science differs from feature development in important ways.

**Uncertainty of outcome.** In software, the question is usually how to build something. In data science, the question is often whether something is possible at all: will the data support a useful model?

**Non-linear progress.** An experiment may fail completely, or a small change may suddenly unlock large improvements. Progress is hard to predict in advance.

**Research-like work.** Exploration, hypothesis testing and reading are essential but hard to express as user stories.

**Dependency on data.** Data access, quality and labelling often block progress in ways outside the team's control.

**Different definition of "working".** A model that runs is not necessarily useful. Its value depends on performance, reliability and how it is used.

**Long feedback loops.** Some models need weeks of data in production before their impact can be measured.

Forcing this work into rigid two-week commitments with fixed scope leads to padded estimates, demoralised teams and misleading progress reports.

## Agile Values Applied to Data Science

The **Manifesto for Agile Software Development** states that its authors value individuals and interactions over processes and tools, working software over comprehensive documentation, customer collaboration over contract negotiation and responding to change over following a plan, while acknowledging there is value in the items on the right.

Translated to data science:

- **Individuals and interactions.** Close collaboration between data scientists, engineers and domain experts matters more than elaborate process.
- **Working results.** Deliver usable insights and models early, even simple ones, rather than perfect solutions late.
- **Customer collaboration.** Involve stakeholders throughout, especially in defining what success means.
- **Responding to change.** Expect to change direction as experiments reveal what the data can and cannot do.

**Google's Rules of Machine Learning** offer complementary advice that fits agile thinking well, including Rule #4: keep the first model simple and get the infrastructure right. The guide argues that the first model provides the biggest boost to a product, so it does not need to be fancy. Shipping a simple baseline early is one of the most agile things a data science team can do.

## Planning at Different Horizons

Agile does not mean having no long-term plan. Data science teams benefit from planning at three horizons. A quarterly or half-year horizon sets themes and outcomes, such as "reduce stockouts for fresh products" or "automate invoice classification", agreed with leadership. A monthly or sprint horizon selects specific experiments, analyses and engineering work that move those outcomes forward. A daily horizon coordinates who is doing what and removes blockers.

Keeping these horizons separate prevents two common failures: teams that drift without direction because they only plan two weeks ahead, and teams that cannot respond to discoveries because every task was fixed months in advance. Outcome-based roadmaps, reviewed regularly, give stakeholders confidence while leaving room for the experimental nature of the work.

## Life Cycle Frameworks

Before choosing a coordination method, it helps to understand the data science life cycle. The **Data Science Process Alliance** catalogues frameworks used for data science projects, including life cycles such as CRISP-DM and coordination approaches such as Scrum, Kanban and Data Driven Scrum, as well as hybrid approaches.

**CRISP-DM** (Cross-Industry Standard Process for Data Mining) describes phases such as business understanding, data understanding, data preparation, modelling, evaluation and deployment, with iteration between them. It remains a useful mental model for planning, as long as it is applied iteratively rather than as a waterfall.

Life cycles describe what work happens; coordination methods such as Scrum and Kanban describe how the team organises it. Most successful teams use both.

## Adapting Scrum

**The Scrum Guide** describes Sprints as fixed-length events of one month or less, within which planning, daily coordination, review and retrospective happen. Scrum can work for data science with adaptations:

**Sprint goals as learning goals.** Instead of "deliver churn model", set goals such as "determine whether usage data predicts churn better than the current rule, with a baseline and evaluation". Learning is a legitimate outcome.

**Timeboxed experiments.** Treat experiments as timeboxed investigations. At the end of the timebox, the team decides whether to continue, pivot or stop, based on evidence.

**Mixed backlog items.** Combine experiments, engineering tasks (pipelines, deployment, monitoring) and analysis requests, each with clear acceptance criteria.

**Reviews with stakeholders.** Show results, including negative ones, and discuss implications. Stakeholders learn what is feasible and help steer.

**Retrospectives.** Reflect on both process and technical practices, such as experiment tracking and data quality.

**Light estimation.** Estimate engineering tasks normally, but treat experiments as timeboxes rather than predicting their outcome.

Scrum fits best when a team works on a product or platform with a regular stream of mixed work and benefits from a steady rhythm of planning and review.

## Adapting Kanban

Kanban focuses on visualising work, limiting work in progress and managing flow. The **Kanban Guides** site offers the Kanban Guide, describing the essential definition, practices and flow metrics, and an expanded Open Guide to Kanban for knowledge work. **Atlassian's** agile resources also offer practical introductions to Kanban boards.

Kanban often suits data science teams well because:

- Work arrives unpredictably, including urgent analysis requests.
- Experiments vary greatly in duration.
- Fixed sprint commitments are less meaningful than smooth flow.

Adaptations for data science include:

- **Board columns reflecting the life cycle**, such as "framing", "data exploration", "experimenting", "evaluation", "productionising" and "monitoring".
- **Work-in-progress limits** to prevent too many parallel experiments, which slow everything down.
- **Explicit policies** for when an experiment moves forward or stops.
- **Flow metrics** such as cycle time for analysis requests and engineering tasks.
- **Regular reviews** with stakeholders even without sprints.

Many teams use a hybrid: Kanban for flow with a regular cadence of planning, review and retrospective.

## Writing Data Science Backlog Items

Good backlog items make uncertain work visible and manageable.

**Hypothesis-based items.** "We believe that adding delivery time features will improve demand forecast accuracy for fresh products. We will know we are right if error on the validation set falls below the current baseline. Timebox: five days."

**Questions for analysis.** "Which customer segments show the largest drop in repeat purchases since the pricing change? Output: short written summary with charts for the commercial team."

**Engineering tasks.** "Automate daily feature pipeline with data quality checks and alerts."

**Spikes.** Short investigations to reduce uncertainty, such as checking whether a data source is usable.

Each item should state the expected outcome, how it will be evaluated and, for experiments, the timebox. This makes progress discussable even when results are uncertain.

## Definition of Done for Models

A clear definition of done prevents the common problem of models that are "finished" in notebooks but never used. A model-level definition of done might include:

- Performance evaluated against a baseline on agreed metrics and data splits.
- Results reviewed by a peer and a domain expert.
- Experiments tracked and reproducible, for example with **MLflow**.
- Code reviewed and tested.
- Data and model documentation written, including limitations.
- Fairness and risk checks completed where relevant.
- Deployment, monitoring and rollback plan in place, or a clear decision not to deploy.
- Stakeholders informed of results and next steps.

For AI systems in high-risk areas under the **EU AI Act**, documentation, risk management, data governance and human oversight requirements should be part of the definition of done.

## Managing Stakeholders and Expectations

Stakeholder management may be the most important part of agile data science.

**Frame problems together.** Agree on the business decision the work supports, how success will be measured and what "good enough" looks like.

**Communicate uncertainty early.** Explain that the first phase is about finding out whether the problem is solvable, and agree decision points.

**Show progress frequently.** Regular reviews with baselines, intermediate results and learnings maintain trust, even when results are negative.

**Celebrate stopping.** Stopping an experiment that will not work is a success if it saves effort. Make that culturally acceptable.

**Protect focus.** Balance ad hoc requests with longer-term work, using explicit capacity allocation such as a share of each sprint or a separate Kanban lane for requests.

## Integrating With Engineering and MLOps

Data science teams rarely deliver value alone. Models need pipelines, serving, monitoring and integration into products. Agile coordination should span data science and engineering.

**Shared backlogs or tight coordination** with ML and software engineers.

**Early productionisation.** Get a simple model into a production-like environment early to reveal integration problems.

**Continuous delivery practices.** **DORA**'s research programme on software delivery performance has popularised measures such as deployment frequency, lead time for changes, change failure rate and time to restore service. Adapted for ML, similar measures help teams track how quickly and safely they can ship model and pipeline changes.

**Monitoring as part of the work.** Model and data monitoring should be backlog items, not afterthoughts.

## Remote and Distributed Data Science Teams

Many data science teams now work across locations and time zones. Agile practices need adjustment for this. Written artefacts become more important: experiment briefs, decision records and short written summaries of results let colleagues catch up asynchronously. Boards must be kept up to date because they replace hallway conversations. Daily coordination can be a short call or an asynchronous written update, depending on overlap hours. Reviews with stakeholders benefit from recorded demos and pre-reads so people can engage regardless of schedule.

Pairing and mentoring require deliberate effort in distributed teams, especially for junior data scientists who learn a great deal from watching experienced colleagues work. Scheduled pairing sessions on experiments, code reviews and analysis help replace informal learning.

## Metrics That Help

Avoid measuring data science teams by story points or number of models. More useful measures include:

- **Time from question to first useful answer** for analysis work.
- **Experiment cycle time**, from hypothesis to decision.
- **Share of models reaching production** and staying in use.
- **Business impact** of deployed models, measured where possible.
- **Delivery measures** for pipelines and model releases, inspired by DORA.
- **Stakeholder satisfaction** and team health.

Combine quantitative measures with regular qualitative review.

## Hiring for Agile Data Science Teams

Hiring managers can look for traits that help people thrive in adaptive, experimental teams:

- **Comfort with uncertainty** and willingness to stop unpromising work.
- **Bias towards simple baselines** and incremental improvement.
- **Communication skills** for explaining results and uncertainty to non-technical stakeholders.
- **Collaboration** with engineers and domain experts.
- **Engineering hygiene**: version control, testing and experiment tracking.
- **Product thinking**: understanding the decision or user the work serves.

Interview questions might include: "Tell us about an experiment you stopped. How did you decide?" or "How would you explain to a manager that a model is not ready?" or "How do you structure a two-week investigation into a new problem?"

Describe your ways of working in job ads. Candidates who value adaptive, collaborative work will be attracted, and those who prefer different structures can self-select.

## Common Anti-Patterns

**Sprint commitments to model accuracy.** Commit to investigations and learning, not to outcomes nobody can guarantee.

**Ceremony overload.** Long meetings designed for large software teams waste data scientists' focus time. Keep events short and purposeful.

**Research without decision points.** Endless exploration without timeboxes drains budgets and trust.

**Notebook-only delivery.** Models that never reach production deliver no value. Include productionisation in the definition of done.

**Ignoring data work.** Data access and quality tasks are often the largest effort and must be visible on the board.

**Separate data science and engineering silos.** Hand-offs slow delivery and lose context.

**Measuring output instead of outcomes.** Count impact, not models or tickets.

## An Illustrative Team Transformation

The following scenario is illustrative. A data science team at a European retailer has used two-week Scrum sprints copied from software teams. Sprints regularly fail because experiments take longer than planned, and stakeholders complain that nothing reaches production.

The new team lead changes the approach. The team adopts a Kanban board with columns for framing, exploration, experimentation, evaluation, productionisation and monitoring, with work-in-progress limits. Experiments become hypothesis-based items with five-day timeboxes and explicit decision criteria. A definition of done for models includes tracking with MLflow, documentation and a deployment or stop decision. A monthly review with stakeholders shows results and decisions. Ad hoc requests go into a separate lane with agreed capacity.

Within six months, more models reach production, stakeholders understand why some ideas were stopped and the team reports less frustration with process.

## Implementation Plan

1. **Map current work**: experiments, analysis requests, engineering tasks and data work.
2. **Choose a coordination method**: Scrum, Kanban or hybrid, based on work patterns.
3. **Design the board** around your data science life cycle.
4. **Write hypothesis-based backlog items** with timeboxes and evaluation criteria.
5. **Agree a definition of done** for models and analyses.
6. **Set up stakeholder reviews** at a regular cadence.
7. **Integrate engineering and MLOps** into the same flow.
8. **Choose outcome-oriented metrics.**
9. **Run retrospectives** and adjust the process.
10. **Reflect ways of working in hiring** and onboarding.

## What the Agile Resources Show

**The Agile Manifesto** sets out the values behind agile approaches.

**The Scrum Guide** defines Sprints as fixed-length events of one month or less with planning, daily coordination, review and retrospective.

**The Kanban Guides** and **Atlassian's agile resources** explain flow-based coordination.

**The Data Science Process Alliance** catalogues data science life cycles and coordination approaches.

**Google's Rules of Machine Learning** encourage simple baselines and end-to-end pipelines first.

**DORA** popularised software delivery measures, **MLflow** supports reproducible experiments, and **the AI Act** shapes the definition of done for high-risk systems.

## Key Takeaways

- Agile for data science teams works when practices are adapted to uncertainty and experimentation.
- Use learning goals, timeboxed experiments and hypothesis-based backlog items.
- Kanban, Scrum or hybrids can work; choose based on the team's work patterns.
- A clear definition of done for models, including productionisation and documentation, prevents notebook-only delivery.
- Honest stakeholder communication and outcome-based metrics build trust.

## Where to Start

Rewrite your team's next three backlog items as hypotheses with timeboxes and evaluation criteria, draft a definition of done for models and schedule a monthly stakeholder review. When you are ready to grow the team, list your first data science vacancy free on OnlyAIJobs via info@onlyaijobs.eu, and browse current roles at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs) to see how other teams describe their ways of working.

## Frequently Asked Questions

### (Scenario: team lead) Should our data science team use Scrum or Kanban?
Either can work. Kanban often suits unpredictable work and varied experiment lengths; Scrum suits teams needing a steady rhythm. Hybrids are common.

### (Scenario: manager) How do we estimate experiments?
Timebox them instead of estimating outcomes, and agree decision criteria for the end of the timebox.

### (Scenario: product owner) Why do sprint goals keep failing for our data scientists?
Goals tied to model accuracy are unpredictable. Use learning goals and timeboxed investigations.

### (Scenario: hiring manager) What should we look for in candidates for agile data teams?
Comfort with uncertainty, simple baselines, communication, collaboration, engineering hygiene and product thinking.

### (Scenario: employer) Can we list data science roles on OnlyAIJobs?
Yes. Your first vacancy is free via info@onlyaijobs.eu.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Should data science teams use Scrum or Kanban?", "acceptedAnswer": {"@type": "Answer", "text": "Either can work; Kanban suits unpredictable work, Scrum suits a steady rhythm, hybrids are common."}},
    {"@type": "Question", "name": "How should data science experiments be estimated?", "acceptedAnswer": {"@type": "Answer", "text": "Timebox them and agree decision criteria rather than estimating outcomes."}},
    {"@type": "Question", "name": "Why do sprint goals fail for data science teams?", "acceptedAnswer": {"@type": "Answer", "text": "Accuracy-based goals are unpredictable; use learning goals and timeboxes."}},
    {"@type": "Question", "name": "What should hiring managers look for in agile data teams?", "acceptedAnswer": {"@type": "Answer", "text": "Comfort with uncertainty, simple baselines, communication and engineering hygiene."}},
    {"@type": "Question", "name": "Can we list data science roles on OnlyAIJobs?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; the first vacancy is free via info@onlyaijobs.eu."}}
  ]
}
</script>
