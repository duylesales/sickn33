---
Title: "Estimating Data Science Projects: How to Plan Uncertain AI Work and Communicate Realistic Timelines"
Keywords: estimating data science projects, data science project estimation, machine learning project timeline, ai project estimation, planning uncertain data work
Buyer Stage: Consideration
Target Persona: B (Experienced AI or ML engineer)
Content Format: Skills Guide
---

# Estimating Data Science Projects: How to Plan Uncertain AI Work and Communicate Realistic Timelines

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Estimating Data Science Projects: How to Plan Uncertain AI Work and Communicate Realistic Timelines",
  "description": "A skills guide to estimating data science projects: why estimation is hard, what to estimate, breaking projects into phases, estimating data work, modelling, evaluation, deployment and adoption, time-boxing and appetite, ranges and confidence, reference class forecasting, risks and buffers, communicating estimates, re-estimating, team practices and common mistakes.",
  "author": {
    "@type": "Organization",
    "name": "OnlyAIJobs",
    "url": "https://onlyaijobs.eu"
  },
  "publisher": {
    "@type": "Organization",
    "name": "OnlyAIJobs",
    "url": "https://onlyaijobs.eu"
  },
  "datePublished": "2028-06-17",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/estimating-data-science-projects"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Project estimation"
    },
    {
      "@type": "Thing",
      "name": "Data science projects"
    },
    {
      "@type": "Thing",
      "name": "Planning under uncertainty"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "Atlassian: Estimation",
      "url": "https://www.atlassian.com/agile/project-management/estimation"
    },
    {
      "@type": "CreativeWork",
      "name": "Basecamp Shape Up",
      "url": "https://basecamp.com/shapeup"
    },
    {
      "@type": "CreativeWork",
      "name": "TDSP (Microsoft)",
      "url": "https://learn.microsoft.com/en-us/azure/architecture/data-science-process/overview"
    },
    {
      "@type": "CreativeWork",
      "name": "Google: Rules of Machine Learning",
      "url": "https://developers.google.com/machine-learning/guides/rules-of-ml"
    },
    {
      "@type": "CreativeWork",
      "name": "Sculley et al. (2015), Hidden Technical Debt in Machine Learning Systems",
      "url": "https://papers.nips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems"
    },
    {
      "@type": "CreativeWork",
      "name": "Martin Fowler: Continuous Delivery for ML",
      "url": "https://martinfowler.com/articles/cd4ml.html"
    },
    {
      "@type": "CreativeWork",
      "name": "Kohavi, Tang and Xu: Trustworthy Online Controlled Experiments",
      "url": "https://experimentguide.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "DORA research",
      "url": "https://dora.dev/research/"
    },
    {
      "@type": "CreativeWork",
      "name": "Harvard Business Review",
      "url": "https://hbr.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "What Matters (OKRs)",
      "url": "https://www.whatmatters.com/"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "Time-boxing"
    },
    {
      "@type": "Thing",
      "name": "Reference class forecasting"
    },
    {
      "@type": "Thing",
      "name": "Estimation ranges"
    },
    {
      "@type": "Thing",
      "name": "Data readiness"
    },
    {
      "@type": "Thing",
      "name": "Spikes"
    },
    {
      "@type": "Thing",
      "name": "Decision points"
    }
  ]
}
</script>

"How long will it take?" is one of the most common questions data scientists hear, and one of the hardest to answer. Stakeholders need timelines to plan budgets, launches and resources. Data scientists know that their work is uncertain: data may be messier than expected, a model may not reach the required quality, and deployment may require infrastructure that does not exist. Many respond by giving optimistic estimates that later slip, or by refusing to estimate at all, which frustrates stakeholders and erodes trust.

Estimating data science projects well is a skill that combines technical understanding, experience, structured thinking and communication. Good estimates are not precise predictions; they are honest statements of what is likely, what is uncertain and what would change the picture. This guide explains why data science estimation is difficult, how to break projects down, which techniques help, how to account for risks, and how to communicate and update estimates in a way that builds trust.

## Why Estimating Data Science Is Hard

**Outcome uncertainty.** Unlike most software features, it is often unknown whether a model can achieve the required quality at all with the available data.

**Data surprises.** Data quality, access, documentation and labelling are frequently worse than expected, and they are discovered only when work begins.

**Non-linear progress.** Experiments may succeed quickly or fail repeatedly. Progress does not accumulate steadily.

**Hidden work.** Sculley and colleagues' paper on hidden technical debt in machine learning systems showed that the model code is a small part of a real ML system; data pipelines, configuration, serving, monitoring and testing make up much of the work and are easily underestimated.

**Dependencies.** Data owners, IT, security, legal and business stakeholders must all contribute, and their availability affects timelines.

**Moving targets.** Requirements and success criteria often change as stakeholders learn what is possible.

**Optimism bias.** People tend to underestimate how long tasks take, a well-documented phenomenon that affects estimates in many fields, as commentary in Harvard Business Review and elsewhere has discussed.

Recognising these factors helps you design estimates that account for them rather than ignoring them.

## What to Estimate

Before estimating, clarify what is being estimated. "The project" is too vague. Useful questions include: What is the deliverable: an analysis, a prototype, a production model, an integrated product feature? What does "done" mean: a model meeting a metric, a system in production, adoption by users? What quality is needed, and how will it be measured? What is in scope, and what is not? Which dependencies are assumed?

Often, stakeholders and data scientists have different deliverables in mind. A data scientist may estimate a prototype model, while the stakeholder expects a production system integrated into the business process. Making the deliverable explicit avoids misunderstandings.

## Break the Project Into Phases

Data science projects typically pass through phases, each with different types of uncertainty. Lifecycle descriptions such as Microsoft's Team Data Science Process can help structure them:

1. **Problem framing and scoping:** understanding the business problem, success criteria and constraints.
2. **Data access and understanding:** obtaining access, exploring data, assessing quality.
3. **Data preparation:** cleaning, integrating, labelling and feature engineering.
4. **Modelling and experimentation:** baselines, model development, iteration.
5. **Evaluation:** offline evaluation, validation, fairness and robustness checks, stakeholder review.
6. **Deployment:** integration, infrastructure, testing, monitoring setup.
7. **Pilot and adoption:** testing with users, measuring impact, training and change.
8. **Operations:** monitoring, maintenance and retraining.

Estimate each phase separately. Early phases often carry the most uncertainty about later phases, so estimates for later phases should be wider and revisited after early phases are complete.


## Estimating Data Work

Data work is the most frequently underestimated part of data science projects. To estimate it more realistically, identify every data source and its owner, and ask how access is obtained and how long approvals typically take. Check whether data is documented, and whether anyone can explain its quirks. Sample the data early, even before formal estimation, to get a sense of quality. Ask whether labels exist, how reliable they are, and how long labelling would take if needed. Consider legal requirements, such as data protection impact assessments, which can take weeks.

If you cannot inspect the data before estimating, treat data preparation as highly uncertain and say so explicitly. Making data readiness a separate milestone, with its own estimate and status, helps stakeholders understand where time goes.

## Estimating Modelling Work

Modelling is where outcome uncertainty is greatest. Practical approaches include:

**Baselines first.** Estimate the time to build a simple baseline, such as a heuristic, a linear model or an off-the-shelf solution. This is usually predictable and provides a reference point. Google's Rules of Machine Learning recommend starting with simple approaches and a solid pipeline before investing in complex models.

**Time-box experiments.** Instead of estimating how long it will take to reach a target metric, allocate a fixed amount of time for experimentation and decide afterwards whether to continue, change approach or stop.

**Define "good enough".** Agree with stakeholders on the minimum quality needed for value. Reaching "good enough" is often much faster than reaching "best possible".

**Use spikes.** Short, focused investigations, sometimes called spikes, can reduce uncertainty before committing to an estimate, for example testing whether a pre-trained model performs adequately on a sample.

## Estimating Evaluation, Deployment and Adoption

Evaluation includes not only computing metrics but also validation by domain experts, fairness and robustness testing, documentation and approvals. In regulated settings, independent model validation can take weeks.

Deployment is often underestimated by data scientists. It includes building or adapting data pipelines for production, packaging and serving the model, integrating with existing systems, testing, security reviews, monitoring and alerting, and rollback procedures. Practices from continuous delivery for machine learning, as described by Martin Fowler and colleagues, can make deployment more predictable over time, but the first deployment in an organisation often takes much longer than later ones.

Adoption includes piloting with users, collecting feedback, adjusting the solution, training users and measuring impact. If impact must be measured with an experiment, include the time needed to reach statistical power, which depends on traffic and effect size, as explained in resources such as Kohavi, Tang and Xu's book on online controlled experiments.

## Time-Boxing and Appetite

An alternative to estimating how long something will take is deciding how much time it is worth. Basecamp's Shape Up methodology calls this "appetite": the amount of time the organisation is willing to invest in a problem. Work is then shaped to fit within that time, with scope adjusted as needed.

For data science, this approach works well. A stakeholder might say: "Improving demand forecasts for fresh products is worth six weeks of work. Show us what you can achieve." The team then designs an approach that can deliver value within six weeks, focusing on the most promising ideas, and presents results and recommendations at the end. This turns estimation from prediction into prioritisation.

## Ranges and Confidence

Single-number estimates suggest precision that does not exist. Ranges communicate uncertainty more honestly. For example: "Data preparation will likely take three to five weeks, assuming access is granted in the first week. If the labels need cleaning, add two to three weeks."

Some teams use three-point estimates: optimistic, most likely and pessimistic. Others express confidence levels: "We are fairly confident this can be done in six to eight weeks, and very confident it can be done in twelve." Atlassian's guidance on estimation and agile practice discusses different estimation techniques, including relative estimation and ranges, that can be adapted for data work.

Ranges should narrow as work progresses. After discovery, uncertainty about data and feasibility is lower, and estimates for later phases can be more precise.

## Reference Class Forecasting

People estimate better when they look at similar past projects rather than imagining the specific project in isolation. This technique, known as reference class forecasting, asks: How long did comparable projects take in practice? If the last three churn models took four to six months from start to production, an estimate of six weeks for a new one deserves scrutiny.

To use reference classes, teams need data on past projects: estimates, actual durations and reasons for differences. Keeping a simple record of projects, with phases and durations, builds this data over time. It also helps identify systematic patterns, such as data access always taking longer than expected.

## Risks and Buffers

Identify the main risks that could affect the timeline: data access delays, poor data quality, model not reaching required quality, integration complexity, key people unavailable, changes in requirements or regulatory reviews. For each, consider likelihood and impact, and decide how to handle it: mitigate early, monitor, or include buffer time.

Add buffers explicitly rather than hiding them in inflated task estimates. A visible buffer, for example "two weeks contingency for data issues", is easier to discuss and manage than padded estimates. Reserve buffers for the project as a whole rather than for every task, since not every risk will materialise.

## Communicating Estimates

How you communicate estimates matters as much as the numbers. Good practices include stating the deliverable and definition of done; giving ranges with assumptions and main risks; separating what is known from what will be learned in early phases; proposing decision points where stakeholders can choose to continue, adjust or stop; explaining what would make the estimate shorter or longer, such as faster data access or a lower quality bar; and offering options, such as a quick prototype in four weeks or a production-ready system in four months.

Avoid saying "it depends" without explaining what it depends on. Stakeholders are more comfortable with uncertainty when they understand it and have a plan for managing it.

## Re-Estimating and Reporting Progress

Estimates are not promises carved in stone. Re-estimate when you learn something important, such as after discovery, when data problems emerge or when requirements change. Communicate changes early, with reasons and options. Late surprises damage trust far more than early adjustments.

Report progress in a way that fits data science work. Percentage complete is misleading for experimental work. Instead, report what was learned, which risks were resolved or have emerged, current best estimates for remaining phases and decisions needed. Goal-setting practices such as OKRs, as described in resources like What Matters, can help connect progress to outcomes rather than activity.

## Team Practices That Improve Estimation

- **Estimate together.** Involve the people who will do the work, and use their different perspectives to identify hidden tasks and risks.
- **Break work down.** Smaller pieces are easier to estimate. If a task cannot be estimated, it may need a spike first.
- **Track actuals.** Record how long tasks and phases actually took, and compare with estimates in retrospectives.
- **Standardise common work.** Templates, reusable pipelines and established deployment processes make future work more predictable. Research on software delivery, such as that of the DORA programme, shows how investment in delivery capabilities improves speed and stability over time.
- **Separate research and delivery.** Plan exploratory work with time-boxes and engineering work with more conventional estimates.
- **Protect focus.** Interruptions and context switching make estimates unreliable. Account for support work explicitly.

## Common Mistakes

- **Estimating only the modelling,** ignoring data, deployment and adoption.
- **Single-point estimates** presented as certain.
- **Committing before seeing the data.**
- **Padding every task** instead of managing buffers visibly.
- **No decision points,** leading to projects that continue without value.
- **Not re-estimating** when new information appears.
- **Reporting percentage complete** for experimental work.
- **Ignoring past data** about how long similar projects took.

## A Worked Example

Consider a data scientist asked to estimate a project to predict which customers of a utility company are likely to fall behind on payments, so that the company can offer support early. The stakeholder asks for a model "in production next quarter".

The data scientist first clarifies the deliverable: a model integrated into the customer service system, with predictions reviewed by staff who contact customers, and a pilot to measure whether early contact reduces arrears. They identify data sources: billing, payment history and customer contact data, owned by different departments. Because the use case involves personal data and decisions affecting customers, a data protection impact assessment and a fairness review are required.

They propose a phased plan. A two-week scoping phase covers clarifying success criteria and starting access requests and the privacy assessment. A four-week discovery phase covers data exploration, a baseline model and a feasibility decision. If the decision is positive, six to ten weeks of development and evaluation follow, including fairness testing and validation, with the range depending on data quality findings. Deployment and integration take four to eight weeks, depending on the customer service system's integration options. A pilot of at least three months then measures impact.

The total timeline from start to pilot results is therefore well beyond one quarter. The data scientist explains this, offering an option to deliver a validated prototype and discovery results within the quarter, with a decision point for continuing. The stakeholder appreciates the clarity and agrees. After discovery, data quality proves better than feared, and the estimate for development is narrowed to six to seven weeks.

This example shows the essence of good estimation: clarify the deliverable, break work into phases, account for data, compliance, deployment and adoption, use ranges and decision points, and communicate honestly.

## Estimating Generative AI Projects

Generative AI projects create a particular estimation trap. A convincing prototype can often be built in days, which leads stakeholders to expect production within weeks. But moving from prototype to reliable production usually takes far longer: building evaluation sets with domain experts, handling edge cases, adding guardrails and security testing, integrating with systems and data, managing costs, and running pilots. Estimates for generative AI work should therefore separate prototype, evaluation, hardening and rollout phases explicitly, and make clear that prototype speed says little about production timelines.

Evaluation deserves its own estimate. Defining what good output looks like, collecting realistic test cases and reviewing results with experts often takes weeks, yet it is the work that determines whether the system can be trusted. Teams that skip or rush evaluation tend to discover quality problems after launch, which costs far more time than planning for them.

## Estimation as a Career Skill

Data scientists who estimate well are trusted with larger projects and more autonomy. Estimation draws on technical judgement, experience with data and systems, awareness of organisational dynamics and clear communication, the same combination that defines senior data scientists. Practising estimation deliberately, by recording estimates, reflecting on outcomes and learning from colleagues, is one of the most effective ways to grow from executing tasks to leading projects.

## Key Takeaways

- Estimating data science projects is hard because of outcome uncertainty, data surprises, hidden engineering work, dependencies and optimism bias.
- Clarify the deliverable and definition of done, then break the project into phases from framing and data access to deployment, adoption and operations.
- Use baselines, spikes, time-boxes and appetite for uncertain work, and ranges, reference classes and visible buffers for estimates.
- Communicate assumptions, risks, options and decision points, and re-estimate early when new information appears.
- Improve over time by estimating together, tracking actuals, standardising common work and treating estimation as a core career skill.

## Where to Start

For your next project, write a phased estimate with ranges, assumptions and one decision point after discovery, and record the actual durations so you can compare them in a retrospective.

To see data science and AI roles in the Netherlands where planning and delivery skills make a difference, browse [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs), free and without an account.

## Frequently Asked Questions

### (Scenario: data scientist asked for a deadline) How do I estimate a data science project when outcomes are uncertain?
Break it into phases, time-box exploratory work with clear decision points, give ranges with stated assumptions for each phase, and re-estimate after discovery when data and feasibility are better understood.

### (Scenario: manager frustrated by slipping timelines) Why do data science projects take longer than estimated?
Common reasons are data access and quality problems, underestimated deployment and integration work, unclear success criteria, dependencies on other teams, changing requirements and optimism bias.

### (Scenario: team lead introducing estimation practices) Should data science teams use story points?
They can for well-defined engineering tasks, but story points work poorly for exploratory research. Many teams combine time-boxed spikes for research with point-based or time-based estimates for engineering work.

### (Scenario: stakeholder needing a budget) How can we budget for a data science project without a precise estimate?
Fund a time-boxed discovery phase first, then decide on further investment based on its results. Use ranges and scenarios for later phases, and agree on decision points where scope or budget can be adjusted.

### (Scenario: data scientist improving estimation skills) How can I get better at estimating?
Record your estimates and actual durations, compare them over time, learn from past projects, break work into smaller pieces, involve teammates in estimation, and make assumptions and risks explicit.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How do I estimate a data science project when outcomes are uncertain?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Break it into phases, time-box exploratory work with clear decision points, give ranges with stated assumptions for each phase, and re-estimate after discovery when data and feasibility are better understood."
      }
    },
    {
      "@type": "Question",
      "name": "Why do data science projects take longer than estimated?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Common reasons are data access and quality problems, underestimated deployment and integration work, unclear success criteria, dependencies on other teams, changing requirements and optimism bias."
      }
    },
    {
      "@type": "Question",
      "name": "Should data science teams use story points?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "They can for well-defined engineering tasks, but story points work poorly for exploratory research. Many teams combine time-boxed spikes for research with point-based or time-based estimates for engineering work."
      }
    },
    {
      "@type": "Question",
      "name": "How can we budget for a data science project without a precise estimate?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Fund a time-boxed discovery phase first, then decide on further investment based on its results. Use ranges and scenarios for later phases, and agree on decision points where scope or budget can be adjusted."
      }
    },
    {
      "@type": "Question",
      "name": "How can I get better at estimating?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Record your estimates and actual durations, compare them over time, learn from past projects, break work into smaller pieces, involve teammates in estimation, and make assumptions and risks explicit."
      }
    }
  ]
}
</script>
