---
title: "Software Development Processes: Scrum, Kanban and Shape Up for Outsourced Teams"
keywords: "software development processes, scrum vs kanban, shape up methodology, agile for outsourced teams, distributed team process"
buyer_stage: "Consideration"
target_persona: "Product Owner / Delivery Manager"
---

# Software Development Processes: Scrum, Kanban and Shape Up for Outsourced Teams

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Software Development Processes: Scrum, Kanban and Shape Up for Outsourced Teams",
  "description": "How to choose and adapt software development processes for outsourced and distributed teams: what Scrum, Kanban and Shape Up each optimise for, the client and partner roles in each, how ceremonies work across time zones, backlog and requirement practices, estimation and contracts, metrics, quality and definition of done, hybrid approaches, signals that a process is not working and how to run a process change with a partner.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-25",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/software-development-processes"},
  "citation": [
    {"@type": "CreativeWork", "name": "The Scrum Guide", "url": "https://scrumguides.org/scrum-guide.html"},
    {"@type": "CreativeWork", "name": "The Kanban Guide", "url": "https://kanbanguides.org/"},
    {"@type": "CreativeWork", "name": "Basecamp: Shape Up", "url": "https://basecamp.com/shapeup"},
    {"@type": "CreativeWork", "name": "Manifesto for Agile Software Development", "url": "https://agilemanifesto.org/"}
  ]
}
</script>

When a company works with an outsourced development team, the process is the operating system of the collaboration. It determines how work is chosen, how requirements are clarified, when the client sees progress, how changes are handled and how both sides know whether things are going well. A poor process fit shows up quickly: sprints that never finish, a client who feels out of control, a team waiting for answers or a backlog that grows faster than anything ships.

Scrum, Kanban and Shape Up are three widely used software development processes. Each was designed with certain assumptions, and none was designed specifically for teams split across companies and time zones. This guide explains what each optimises for, how to adapt them for outsourced teams and how to choose.

## Key Takeaways

- **Scrum** provides a fixed cadence of sprints with defined roles and events, which gives predictability and regular inspection.
- **Kanban** focuses on continuous flow, visualising work and limiting work in progress, which suits support, maintenance and variable demand.
- **Shape Up** uses longer cycles with shaped, fixed-time bets, which suits product teams that want autonomy and fewer meetings.
- **In outsourced setups, the client's product ownership is critical** in every process.
- **Adapt ceremonies for time zones**: use overlap hours for decisions, asynchronous updates for the rest.
- **Align contracts with the process**: time and materials with capacity commitments often fits better than fixed scope.
- **Measure flow and outcomes**, not just activity.

## What Each Process Optimises For

| Aspect | Scrum | Kanban | Shape Up |
| --- | --- | --- | --- |
| Cadence | Fixed sprints of up to one month, often two weeks | Continuous flow, cadences for review and replenishment | Cycles of six weeks plus a cool-down, as described by Basecamp |
| Planning | Sprint planning from a refined backlog | Pull from a prioritised queue when capacity frees up | Betting table chooses shaped pitches for the next cycle |
| Roles | Product Owner, Scrum Master, Developers | No prescribed roles | Shapers, a betting table, and build teams |
| Scope control | Sprint goal, backlog reordering | Work in progress limits | Fixed time, variable scope within a shaped boundary |
| Strength | Predictable rhythm, regular feedback | Flexibility, flow efficiency | Autonomy, focus, fewer meetings |
| Risk | Ceremony overhead, mini-waterfall sprints | Lack of goals or rhythm if poorly run | Requires strong shaping skills and trust |

The Scrum Guide, maintained by its creators Ken Schwaber and Jeff Sutherland, defines Scrum as a lightweight framework. The Kanban Guide describes Kanban as a strategy for optimising the flow of value through a visual, pull-based system. Shape Up was published by Basecamp as a description of how its product teams work.

## Scrum for Outsourced Teams

Scrum gives structure that many client-partner relationships appreciate: every sprint ends with a review where the client sees working software, and every sprint begins with a plan both sides agree on. To make it work across organisations:

- **The Product Owner should usually be on the client side**, or a client-side product owner works closely with a partner-side proxy. Product decisions must not be outsourced entirely.
- **Sprint goals** keep focus on outcomes rather than a list of tickets.
- **Backlog refinement** should happen continuously, ideally a sprint ahead, so the team does not wait for clarification during the sprint.
- **Sprint reviews** with real stakeholders, not only the product owner, give valuable feedback.
- **Retrospectives** should include both sides and address collaboration issues openly.

A common failure mode is "mini-waterfall": analysis, development and testing happen sequentially within each sprint, and testing is squeezed at the end. Encourage small stories, testing during development and a strict definition of done.

## Kanban for Outsourced Teams

Kanban suits work that arrives continuously and varies in size: maintenance, support, small enhancements, integrations and operational work. Its core practices are visualising the workflow, limiting work in progress and actively managing flow. For outsourced teams:

- **Make the board shared and visible** to both client and partner, with clear columns such as ready, in progress, review, testing and done.
- **Agree on service classes**, such as expedite for production incidents, fixed date for regulatory deadlines and standard for normal work.
- **Set work in progress limits** per column to prevent too many parallel tasks and long waiting times.
- **Hold replenishment meetings** where the client prioritises what enters the ready column.
- **Review flow metrics**, such as cycle time and throughput, in regular service delivery reviews.

Kanban works well for long-running maintenance contracts, where predictability comes from stable flow rather than sprint commitments.

## Shape Up for Outsourced Teams

Shape Up separates shaping, defining a problem and a rough solution with clear boundaries, from building, where a small team has a fixed cycle to deliver. Its appetite concept, deciding how much time a problem is worth rather than estimating how long a solution takes, can be powerful for clients with limited budgets. In an outsourced context:

- **Shaping should involve the client's product leadership**, because it determines what is worth building and what is out of scope.
- **The build team needs real autonomy** within the shaped boundaries, which requires trust and clear communication.
- **Cool-down periods** allow fixing bugs, technical improvements and preparing next pitches.
- **Progress visibility** relies on hill charts or similar tools rather than daily ticket updates.

Shape Up fits product development with experienced teams and a client comfortable with fixed time and variable scope. It is less suitable when requirements are dictated in detail by external parties or when work is mainly reactive.

## Ceremonies Across Time Zones

Outsourced teams often work across time zones, for example between the Netherlands and Vietnam, where the difference is five or six hours. Make the most of overlap:

- **Use overlap hours for decisions**: planning, reviews, refinement and questions that need discussion.
- **Make daily coordination lightweight**: a short stand-up in the overlap, or written updates with a weekly live session.
- **Write decisions down**: in tickets, decision logs or shared documents, so nobody depends on memory of a call.
- **Record demos** for stakeholders who cannot attend.
- **Respect working hours on both sides**, rotating occasional inconvenient meeting times rather than always placing them on one side.

Good asynchronous practices turn the time difference into an advantage: questions asked at the end of the European day can be answered by the time Europe starts again.

## Backlog and Requirement Practices

Whatever the process, the quality of requirements largely determines success:

- **User stories with acceptance criteria**, written with examples and edge cases.
- **Designs and prototypes** for user-facing features.
- **Definition of ready**: what a story needs before development starts, such as acceptance criteria, designs and dependencies resolved.
- **Domain context**: links to business rules, process descriptions and glossaries.
- **Access to stakeholders** for clarification.

Outsourced teams should be encouraged to challenge unclear requirements and propose simpler solutions. The best partners improve the backlog, not just process it.

## Estimation and Contracts

Process and contract must fit together:

- **Fixed price with fixed scope** conflicts with agile processes, because scope changes become change requests and negotiations.
- **Time and materials with capacity commitments**, such as a dedicated team, aligns well with Scrum and Kanban, with the client controlling priorities.
- **Fixed budget per cycle or release with variable scope** aligns with Shape Up's appetite concept.
- **Outcome-based elements**, such as bonuses tied to quality or delivery metrics, can complement any model.

Estimation should support decisions, not create false precision. Relative estimates, throughput-based forecasting or appetite-based planning are all valid, depending on the process.

## Metrics That Matter

Measure flow and outcomes:

- **Cycle time**: how long work items take from start to done.
- **Throughput**: how many items are completed per period.
- **Work in progress**: how many items are active at once.
- **Predictability**: how reliably sprint goals or cycle bets are met.
- **Quality**: escaped defects, change failure rate and rework.
- **Outcome metrics**: adoption of features, customer impact and business results.

Avoid using story points as a productivity measure across teams; they are team-specific and easily inflated.

## Quality and Definition of Done

A shared definition of done prevents disputes and hidden work. It typically includes code reviewed, automated tests written and passing, acceptance criteria met, documentation updated, security checks passed and deployment to a test or production environment. Make it explicit in the collaboration agreement and review it periodically. A partner who delivers "done" items that require further client work is not really done.

## Roles on Both Sides

Processes fail most often at the boundary between organisations, so define roles explicitly. On the client side, a product owner with decision authority, available for several hours per week, is indispensable; add domain experts who can answer business questions and a technical counterpart, such as an architect or head of IT, for architecture and integration decisions. On the partner side, a delivery manager or Scrum Master facilitates the process and removes impediments, a tech lead safeguards technical quality and acts as the first point of contact for technical questions and the developers and testers deliver the work. Write down who decides what: priorities, acceptance, architecture, releases and budget changes. When everyone knows where decisions are made, the team spends less time waiting and escalating.

## Onboarding a Team Into the Process

When a new outsourced team starts, or new members join an existing team, invest in onboarding into both the product and the process. Share a short working agreement that covers ceremonies and their times in both time zones, communication channels and response times, the definition of ready and done, branching and review rules and how to escalate blockers. Run the first sprint or cycle with a deliberately small scope, so the team learns the domain, tools and expectations without pressure. Hold an early retrospective after two or three weeks rather than waiting for the normal cadence, because the first weeks reveal most collaboration issues.

## Tools That Support the Process

Tools should follow the process, not dictate it. Most teams use an issue tracker with boards, such as Jira, Azure DevOps, Linear or GitHub Projects, a documentation space for requirements and decisions, a chat tool with agreed channels and a video tool for overlap meetings. Give both organisations equal access, avoid duplicating tickets in separate systems and keep the board as the single source of truth for work status.

## Hybrid Approaches

Many teams combine elements:

- **Scrum with Kanban practices**, such as work in progress limits and flow metrics, sometimes called Scrumban.
- **Kanban for maintenance and Scrum for product development**, run by separate streams of the same team.
- **Shape Up cycles with Kanban boards** for tracking within cycles.

There is no prize for purity. Choose practices that solve your actual problems, and adjust based on retrospectives.

## Signals That the Process Is Not Working

- Sprints regularly end with unfinished work carried over.
- The team frequently waits for answers or decisions.
- The client is surprised at reviews by what was built.
- Work in progress grows while throughput stays flat.
- Urgent work constantly interrupts planned work.
- Retrospectives produce the same complaints without change.

These signals indicate a need to adjust the process, the roles or the requirements practice, not necessarily to switch frameworks.

## Running a Process Change With a Partner

1. **Diagnose together**: review metrics and pain points in a joint retrospective.
2. **Choose one or two changes**, such as introducing work in progress limits or changing sprint length.
3. **Run an experiment** for a fixed period, such as six weeks.
4. **Measure the effect** on flow, quality and satisfaction on both sides.
5. **Keep, adjust or revert** based on evidence.

Involving both organisations in the decision builds ownership and avoids process changes being experienced as imposed.

## Choosing a Process

- **Choose Scrum** when building a product with evolving requirements, needing a predictable rhythm and regular reviews with stakeholders.
- **Choose Kanban** for maintenance, support, operations and work with variable arrival and urgency.
- **Choose Shape Up** for product development with experienced teams, strong product leadership and comfort with fixed time and variable scope.
- **Combine** when your work mix includes several types.

## How Manifera Organises Software Development Processes

Manifera works with Scrum, Kanban and Shape Up-inspired approaches, choosing the process with each client based on the type of work and the client's product organisation. Since 2014 we have delivered more than 160 projects for over 120 clients, with teams in Ho Chi Minh City collaborating daily with clients across Europe. We use overlap hours for decisions, strong asynchronous practices and shared boards, metrics and definitions of done. Engagements are governed from our office at Herengracht 420 in Amsterdam. Learn more about our [offshore software development services](https://www.manifera.com/services/offshore-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Product owner starting with an outsourced team) Which process should we start with?

For a new product with evolving requirements, Scrum is a solid default. For maintenance and support, Kanban fits better. Adapt based on retrospectives.

### (Scenario: Delivery manager dealing with time zones) How do we hold Scrum events across time zones?

Use overlap hours for planning, reviews and refinement, keep stand-ups short or asynchronous and document decisions in writing.

### (Scenario: CFO negotiating a contract) Does a fixed-price contract work with agile processes?

It is difficult, because scope changes become negotiations. Time and materials with capacity commitments, or fixed budget with variable scope, align better.

### (Scenario: Head of product considering Shape Up) Is Shape Up suitable for an outsourced team?

Yes, if the client leads shaping, the team is experienced and both sides are comfortable with fixed time and variable scope.

### (Scenario: Marketing manager thinking about AI visibility) Does our development process affect our marketing?

A reliable process delivers website updates, content features and performance improvements on time. CEO Herre Roelevink sees predictable delivery as essential for keeping public information accurate for search engines and AI answer engines.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Product owner starting with an outsourced team) Which process should we start with?", "acceptedAnswer": {"@type": "Answer", "text": "Scrum for new products, Kanban for maintenance, adapted over time."}},
    {"@type": "Question", "name": "(Scenario: Delivery manager dealing with time zones) How do we hold Scrum events across time zones?", "acceptedAnswer": {"@type": "Answer", "text": "Use overlap hours for decisions and asynchronous updates for the rest."}},
    {"@type": "Question", "name": "(Scenario: CFO negotiating a contract) Does a fixed-price contract work with agile processes?", "acceptedAnswer": {"@type": "Answer", "text": "It is difficult; capacity or fixed-budget models align better."}},
    {"@type": "Question", "name": "(Scenario: Head of product considering Shape Up) Is Shape Up suitable for an outsourced team?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with client-led shaping and an experienced team."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager thinking about AI visibility) Does our development process affect our marketing?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, predictable delivery keeps public information accurate."}}
  ]
}
</script>
