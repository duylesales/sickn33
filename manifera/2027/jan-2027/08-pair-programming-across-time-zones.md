---
title: "Pair Programming Across Time Zones: Making Amsterdam and Ho Chi Minh City Work as One Team"
keywords: "pair programming across time zones, remote pair programming, distributed team collaboration, follow the sun development, offshore collaboration practices"
buyer_stage: "Consideration"
target_persona: "VP of Engineering / Engineering Manager"
---

# Pair Programming Across Time Zones: Making Amsterdam and Ho Chi Minh City Work as One Team

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Pair Programming Across Time Zones: Making Amsterdam and Ho Chi Minh City Work as One Team",
  "description": "How distributed engineering teams use pair programming, mob sessions and structured handovers across European and Southeast Asian time zones: using the daily overlap window, when pairing pays off, tooling, roles and rotation, asynchronous pairing, handover rituals, avoiding burnout, measuring the effect and building trust between offices.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-04",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/pair-programming-across-time-zones"},
  "citation": [
    {"@type": "CreativeWork", "name": "Martin Fowler: On Pair Programming", "url": "https://martinfowler.com/articles/on-pair-programming.html"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Visual Studio Live Share", "url": "https://learn.microsoft.com/en-us/visualstudio/liveshare/"},
    {"@type": "CreativeWork", "name": "DORA Research", "url": "https://dora.dev/research/"}
  ]
}
</script>

At 09:00 in Amsterdam it is 15:00 in Ho Chi Minh City in winter, and 14:00 in summer. For a distributed engineering team, those few shared hours each day are the most valuable time of the week. Spend them on status meetings and they disappear. Spend them on focused collaboration and they can turn two offices into one team. Pair programming across time zones is one of the most effective, and most misunderstood, ways to use that window.

This guide explains how distributed teams make pairing work between Europe and Southeast Asia, when it pays off, when it does not, and how to combine it with asynchronous practices so both offices stay productive outside the overlap.

## Key Takeaways

- **The overlap window is scarce**: protect it for collaboration, not reporting.
- **Pair on high-value work**: complex changes, onboarding, unfamiliar areas and critical bugs.
- **Rotate pairs across offices** so knowledge and relationships spread.
- **Use structured handovers** so work continues after the overlap ends.
- **Good tooling and audio matter more than video quality.**
- **Watch fatigue**: remote pairing is intense; limit sessions and take breaks.

## Why Pair Across Offices at All

Martin Fowler's article on pair programming, co-written with Birgitta Böckeler, describes the benefits: knowledge sharing, fewer defects, better design discussions, focus and faster onboarding, along with the costs, such as fatigue and the effort of constant communication. In a distributed team, the knowledge-sharing benefit becomes even more important. Without deliberate collaboration, offices drift into separate sub-teams with separate habits, and work is handed over like a parcel rather than built together.

Pairing across offices builds a shared understanding of the codebase, a shared standard of quality and personal relationships that make written communication easier the rest of the day.

## Understanding the Overlap

Vietnam uses UTC+7 all year. The Netherlands uses CET, UTC+1, in winter and CEST, UTC+2, in summer. The time difference is six hours in winter and five in summer. A typical overlap:

| Amsterdam | Ho Chi Minh City (winter) | Ho Chi Minh City (summer) |
| --- | --- | --- |
| 08:30 | 14:30 | 13:30 |
| 10:00 | 16:00 | 15:00 |
| 11:30 | 17:30 | 16:30 |
| 12:00 | 18:00 | 17:00 |

With engineers in Vietnam starting a little later and those in Amsterdam starting a little earlier, three to four hours of real overlap are realistic. Daylight saving changes in March and October shift meetings; announce them in advance.

## What to Pair On

Not everything benefits from pairing. Prioritise:

- **Onboarding**: new team members pair with experienced ones in both directions.
- **Complex or risky changes**: payment logic, data migrations, security-sensitive code.
- **Unfamiliar areas**: when an engineer enters a part of the codebase they do not know.
- **Critical bugs and incidents**: two people diagnose faster and make fewer mistakes under pressure.
- **Design spikes**: exploring an approach before committing.

Routine tasks, such as simple bug fixes or small UI changes, are usually better done individually with a review.

## Roles and Rotation

Classic pairing uses a driver, who types, and a navigator, who thinks ahead and reviews. Remote pairing works better with explicit role switching, for example every 25 minutes, because it keeps both people engaged. Rotate pairs across offices weekly or per feature. A pair that always consists of the same two people becomes a mini-team; rotation spreads knowledge.

Mob or ensemble sessions, where three to five people work on one problem, are useful for difficult design questions or onboarding a group. Keep them short and focused.

## Tooling

Remote pairing needs:

- **Shared editing**: collaborative editing tools such as Visual Studio Code Live Share let both people edit and navigate the same code from their own environments, as Microsoft's documentation describes.
- **Shared terminals and environments** where needed, or cloud development environments both can access.
- **Good audio**: a decent headset and a quiet room make a bigger difference than video quality.
- **Screen sharing** as a fallback.
- **A shared notes document** for decisions and follow-ups during the session.

Make sure tooling is approved by security, especially when sessions involve access to sensitive environments.

## Asynchronous Pairing and Handovers

Outside the overlap, collaboration continues asynchronously:

- **Handover notes** at the end of each office's day: what was done, what is next, open questions, links to branches and pull requests.
- **Draft pull requests** opened early, so colleagues in the other office can review and comment while the author is offline.
- **Recorded walkthroughs** of complex changes, a few minutes long, for colleagues to watch at the start of their day.
- **Clear next steps** written in tickets, so work can continue without waiting for a meeting.

Done well, this creates a follow-the-sun rhythm: Vietnam builds during its day, Amsterdam reviews and continues during its day and the cycle time for changes shortens.

## A Daily Rhythm That Works

A rhythm many distributed teams adopt:

1. **Start of overlap**: a short daily stand-up with both offices.
2. **Overlap hours**: pairing and mob sessions on prioritised work, plus design discussions.
3. **End of Vietnamese day**: written handover from the Ho Chi Minh City engineers.
4. **European afternoon**: European engineers continue, review and prepare questions.
5. **End of European day**: written handover for the next Vietnamese morning, where engineers pick up reviews and questions.

Protect the overlap hours from non-essential meetings.

## Fatigue and Wellbeing

Remote pairing is mentally demanding. Long sessions without breaks reduce quality and morale. Practical limits: sessions of 60 to 90 minutes, breaks between them, no more than a few hours of pairing per day per person and pairing-free days for focused individual work. Watch for meeting creep in the overlap: if engineers in Vietnam regularly stay late for meetings, adjust schedules so the burden is shared fairly between offices.

## Cultural and Communication Aspects

Pairing exposes communication styles. Some engineers wait to be asked before suggesting alternatives; others challenge every line. Agree on norms: think aloud, ask questions freely, disagree respectfully and switch roles without hesitation. Leads should model this behaviour. Over time, pairing becomes one of the strongest tools for building trust across cultures, because people learn how their colleagues think, not just what they deliver.

## Pairing Patterns Beyond Driver and Navigator

Several pairing styles suit distributed teams in different situations. **Ping-pong pairing** works well with test-driven development: one person writes a failing test, the other makes it pass and writes the next test, and the keyboard changes hands continuously. It keeps both people engaged and produces well-tested code. **Strong-style pairing**, where an idea must pass through someone else's hands to reach the computer, is effective for onboarding: the experienced engineer navigates and the newcomer types, so knowledge transfers through doing. **Tour guide sessions**, where one person walks the other through an unfamiliar part of the system, are a light form of pairing useful at the start of a new assignment. Choosing the right style for the purpose keeps sessions productive and avoids the passive "watching someone type" experience that gives remote pairing a bad name.

## Pairing With Product and Design

Pairing is not only for engineers. Short sessions between a developer in Ho Chi Minh City and a product owner or designer in Amsterdam, during the overlap, resolve questions that would otherwise take a day of back-and-forth messages: how should this edge case behave, what does this label mean for the customer, is this interaction what the design intended. Making product people available for such sessions, even for twenty minutes a day, removes much of the friction that distributed teams attribute to "communication problems".

## Security and Confidentiality in Remote Sessions

Pairing sessions often involve access to code, logs and sometimes data that must be protected. Use approved collaboration tools with company accounts, avoid sharing screens that show credentials or customer data, prefer anonymised data in development environments and close shared sessions when they end. If sessions are recorded for knowledge sharing, store recordings securely and delete them according to a defined retention period. These habits matter for clients in regulated industries, whose auditors may ask how remote collaboration is controlled.

## Making Time Zone Differences Fair

Fairness is easy to overlook when one office is the client and the other is the provider. If every meeting falls at the end of the Vietnamese day, engineers there carry the cost of late evenings while colleagues in Europe meet in their morning. Rotate the timing of recurring meetings when possible, keep the overlap for work that needs both offices and record sessions so attendance outside working hours is not expected. Teams that share the burden fairly report higher engagement on both sides.

## Measuring the Effect

Do not measure pairing by hours spent. Look at outcomes:

- Time for new team members to complete their first independent changes.
- Defect rates in areas where pairing is used versus not.
- Cycle time from first commit to production.
- Number of people able to work confidently in each part of the codebase.
- Team health and engagement in retrospectives.

DORA's research links practices such as small batches, fast feedback and collaborative culture with better delivery performance. Pairing supports all three when used deliberately.

## Common Mistakes

- **Pairing on everything**, which exhausts people and slows routine work.
- **Always pairing within the same office**, leaving the distributed team split.
- **No handover discipline**, so work stops when the overlap ends.
- **Poor audio and tooling**, making sessions frustrating.
- **Scheduling all meetings in the overlap**, leaving no time for pairing.
- **Ignoring time zone fairness**, so one office always works late.

## Starting Small

Introduce pairing gradually: one or two cross-office pairing sessions per week on onboarding and complex tasks, a retrospective after a month and adjustments based on what the team experienced. Pairing should feel like a useful tool, not a mandatory ritual.

## Code Review Still Matters

Pairing does not remove the need for code review, but it changes it. Changes written in a pair have already been reviewed continuously, so many teams accept a lighter formal review for paired work, for example one approval instead of two. Make the rule explicit in your definition of done. For unpaired work, asynchronous reviews across offices remain essential and benefit from the relationships pairing builds: reviewers who know each other give clearer, kinder and more useful feedback.

## Pairing for Incident Response

Incidents are the moment when distributed teams either shine or fracture. Agree in advance that serious incidents are handled by a pair or small group, ideally spanning both offices during overlap hours, with one person investigating and one coordinating communication. Outside the overlap, the on-call engineer should know exactly whom to wake in the other office for what. Practising incident handling in pairs during calm periods, for example in game days, makes real incidents less chaotic.

## Onboarding New Engineers Through Pairing

New engineers in either office learn fastest by pairing. A practical onboarding pattern is a pairing schedule for the first two weeks: each day, the new engineer pairs for one session with a different team member from either office, on real tickets. By the end, they have worked with most of the team, seen several parts of the codebase and built relationships across offices. Combine this with a buddy for questions and a small first task they complete alone, so they also build confidence working independently.

## Physical Visits Still Help

No tool replaces spending time together. Teams that meet in person once or twice a year, whether in Amsterdam or Ho Chi Minh City, report much smoother remote collaboration afterwards. Use visits for relationship building, joint planning and intense pairing on difficult problems, not only for meetings. The investment is small compared with the cost of misunderstandings in a distributed team that has never met.

## How Manifera Runs Distributed Teams

Manifera was built around collaboration between Europe and Southeast Asia. Since 2014, our engineers at the development centre in Ho Chi Minh City have worked with clients' teams across Europe, coordinated from our Amsterdam office at Herengracht 420, and our Singapore presence connects us with the wider APAC region. Our [offshore software development](https://www.manifera.com/services/offshore-software-development/) teams use the overlap window for pairing and design work, structured handovers for the rest of the day and regular visits to build relationships, combining Dutch project discipline with Vietnamese engineering talent across more than 160 projects. Read more on our [about page](https://www.manifera.com/about-us/).

## Frequently Asked Questions (FAQ)

### (Scenario: Engineering manager doubting feasibility) Is pair programming realistic with a five or six hour time difference?

Yes, within the daily overlap of three to four hours. Use that window for pairing on high-value work and rely on structured handovers outside it.

### (Scenario: VP of Engineering protecting productivity) Doesn't pairing halve our output?

Not when used selectively. Pairing on complex, risky or unfamiliar work tends to reduce defects and rework and speeds up onboarding, while routine tasks are done individually.

### (Scenario: Team lead choosing tools) What tools do we need for remote pairing?

Collaborative editing such as Live Share, shared environments where needed, good headsets, screen sharing as a fallback and a shared notes document. Get tools approved by security first.

### (Scenario: HR director worried about wellbeing) How do we prevent burnout in remote pairing?

Limit sessions to 60 to 90 minutes, schedule breaks, keep pairing-free time and share the burden of late or early meetings fairly between offices.

### (Scenario: CEO building employer brand) Does a distributed way of working help attract talent and customers?

It can. Openly describing how your teams collaborate across offices shows maturity to candidates and customers. CEO Herre Roelevink encourages teams to write about their practices, which also helps search engines and AI answer engines describe accurately how the company works.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Engineering manager doubting feasibility) Is pair programming realistic with a five or six hour time difference?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, within the daily overlap, combined with structured handovers."}},
    {"@type": "Question", "name": "(Scenario: VP of Engineering protecting productivity) Doesn't pairing halve our output?", "acceptedAnswer": {"@type": "Answer", "text": "Not when used selectively on complex, risky or unfamiliar work."}},
    {"@type": "Question", "name": "(Scenario: Team lead choosing tools) What tools do we need for remote pairing?", "acceptedAnswer": {"@type": "Answer", "text": "Collaborative editing, shared environments, good audio and shared notes."}},
    {"@type": "Question", "name": "(Scenario: HR director worried about wellbeing) How do we prevent burnout in remote pairing?", "acceptedAnswer": {"@type": "Answer", "text": "Limit sessions, schedule breaks and share time zone burden fairly."}},
    {"@type": "Question", "name": "(Scenario: CEO building employer brand) Does a distributed way of working help attract talent and customers?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, when practices are described openly."}}
  ]
}
</script>
