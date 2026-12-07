---
Title: "Data Analyst Interview Questions: SQL, Excel, Dashboards, Case Studies and the Business Sense Employers Test"
Keywords: data analyst interview questions, data analyst interview, analytics interview questions, junior data analyst interview, data analyst case study, OnlyAIJobs
Buyer Stage: Decision
Target Persona: A (Student or recent graduate)
Content Format: Interview Guide
---

# Data Analyst Interview Questions: SQL, Excel, Dashboards, Case Studies and the Business Sense Employers Test

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Data Analyst Interview Questions: SQL, Excel, Dashboards, Case Studies and the Business Sense Employers Test",
  "description": "An interview guide to data analyst interview questions for graduates and career switchers in Europe: the interview loop, SQL and spreadsheet questions, statistics, dashboards and visualisation, business case studies, metric questions, data quality, stakeholder questions and preparation.",
  "author": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "publisher": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "datePublished": "2028-01-31",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://onlyaijobs.eu/blog/data-analyst-interview-questions"},
  "inLanguage": "en",
  "citation": [
    {"@type": "CreativeWork", "name": "PostgreSQL documentation", "url": "https://www.postgresql.org/docs/current/"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Power BI documentation", "url": "https://learn.microsoft.com/en-us/power-bi/"},
    {"@type": "CreativeWork", "name": "Tableau Desktop help", "url": "https://help.tableau.com/current/pro/desktop/en-us/default.htm"},
    {"@type": "CreativeWork", "name": "pandas documentation", "url": "https://pandas.pydata.org/docs/"},
    {"@type": "CreativeWork", "name": "Google Data Analytics Certificate", "url": "https://grow.google/certificates/data-analytics/"},
    {"@type": "CreativeWork", "name": "Storytelling with Data", "url": "https://www.storytellingwithdata.com/"},
    {"@type": "CreativeWork", "name": "Financial Times: Chart Doctor and Visual Vocabulary", "url": "https://github.com/Financial-Times/chart-doctor"},
    {"@type": "CreativeWork", "name": "Khan Academy: Statistics and probability", "url": "https://www.khanacademy.org/math/statistics-probability"},
    {"@type": "CreativeWork", "name": "CBS open data", "url": "https://www.cbs.nl/en-gb/our-services/open-data"},
    {"@type": "CreativeWork", "name": "Eurostat", "url": "https://ec.europa.eu/eurostat/web/main/home"},
    {"@type": "CreativeWork", "name": "Regulation (EU) 2016/679 (GDPR) on EUR-Lex", "url": "https://eur-lex.europa.eu/eli/reg/2016/679/oj"}
  ],
  "mentions": [
    {"@type": "Organization", "name": "OnlyAIJobs"},
    {"@type": "Thing", "name": "Data analysis"},
    {"@type": "Thing", "name": "SQL"},
    {"@type": "Thing", "name": "Dashboards"},
    {"@type": "Thing", "name": "Business metrics"},
    {"@type": "Thing", "name": "Technical interviews"}
  ]
}
</script>

Data analyst roles are one of the most common first jobs in data across Europe. Retailers, banks, insurers, logistics companies, hospitals, municipalities, energy firms and software companies all need people who can turn raw data into answers that help someone decide something. Because the role is so widespread, interview processes vary enormously, from a single conversation with a team lead at a small company to multi-stage processes with online tests, take-home assignments and case interviews at large employers.

Yet the core of what is tested is surprisingly consistent. Data analyst interview questions check whether you can get data out of a database, clean and combine it, calculate the right numbers, show them clearly, reason about what they mean and communicate with people who do not live in spreadsheets. This guide walks through each of those areas with representative questions and explains what strong answers look like. It is written for graduates, students and career switchers preparing for junior or medior analyst roles.

The questions below are illustrative, written to reflect common patterns rather than copied from any employer. For deeper SQL practice, see our dedicated guide to SQL interview questions for data roles; here SQL is one part of a broader picture.

## The Typical Data Analyst Interview Process

Most processes combine several of these steps:

1. **Recruiter or HR screen**: motivation, availability, salary expectations, language skills and work authorisation.
2. **Technical screen**: an online SQL or spreadsheet test, or a short live exercise.
3. **Take-home assignment**: a dataset with questions, often ending in a short presentation or report.
4. **Case interview**: a business problem discussed live, sometimes with data.
5. **Hiring manager interview**: motivation, past projects, collaboration and fit with the team's work.
6. **Stakeholder interview**: sometimes a conversation with someone from the business who would use your work.

Not every employer uses every step. Small companies often combine technical and motivational questions into one or two conversations. Large organisations and graduate programmes tend to use structured online tests early.

## Theme 1: SQL

**Representative questions:**

- "Write a query that returns monthly revenue per country for the last twelve months."
- "Find customers who placed an order in January but not in February."
- "What is the difference between INNER JOIN and LEFT JOIN? When would a LEFT JOIN give unexpected duplicates?"
- "Rank products by revenue within each category."
- "What is the difference between WHERE and HAVING?"

**What strong answers contain.** Correct syntax matters, but interviewers also watch how you think. Strong candidates restate the question, ask about edge cases (time zones, refunds, cancelled orders, missing countries), write the query step by step and check the result for plausibility. They know joins, grouping, filtering before and after aggregation, common table expressions and window functions such as ROW_NUMBER, RANK and running totals. The PostgreSQL documentation is a reliable free reference for window functions and other standard SQL features.

Explaining why a join can multiply rows, for example when joining orders to a table with multiple rows per customer, is a classic test of understanding. So is handling NULL values correctly in comparisons and aggregates.

## Theme 2: Spreadsheets

**Representative questions:**

- "How would you combine two sheets with customer IDs in Excel?"
- "Explain what a pivot table does."
- "How would you find duplicate records in a spreadsheet?"
- "When would you move an analysis from Excel to SQL or Python?"

**What strong answers contain.** Many analyst roles still rely heavily on spreadsheets, especially in finance, operations and smaller companies. Strong candidates know lookup functions such as XLOOKUP or INDEX and MATCH, pivot tables, conditional formulas, basic data validation and how to structure a workbook so others can follow it. They also know the limits: large datasets, repeated manual steps and complex joins are better handled in SQL, Python or BI tools, because spreadsheets make errors hard to spot and processes hard to reproduce.

## Theme 3: Python or R (When Required)

**Representative questions:**

- "How would you load a CSV, clean missing values and group by a column in pandas?"
- "What is the difference between merge and concat in pandas?"
- "How would you automate a weekly report?"

**What strong answers contain.** Not every analyst role requires programming, but many do, and it is often what separates medior from junior candidates. Strong candidates show basic fluency with pandas for loading, filtering, grouping, merging and reshaping data, and understand how to make an analysis reproducible with scripts or notebooks. The pandas documentation includes user guides on these operations. If the job ad lists R instead, the same concepts apply with the tidyverse.

## Theme 4: Statistics for Analysts

**Representative questions:**

- "Mean or median: which would you report for salaries, and why?"
- "What is a confidence interval?"
- "An A/B test shows a 2 percent uplift with a p-value of 0.04. What do you tell the product manager?"
- "What is the difference between correlation and causation? Give a business example."
- "What is Simpson's paradox?"

**What strong answers contain.** Median is more robust when distributions are skewed, as salaries and order values usually are. A confidence interval gives a range of plausible values for a quantity given the data and assumptions. For the A/B test, strong candidates explain what the p-value does and does not mean, ask about sample size, test duration, multiple comparisons and practical significance, and recommend considering the confidence interval for the effect size rather than only the threshold.

On correlation and causation, a good example is ice cream sales and sunburn both rising in summer. Simpson's paradox occurs when a trend in aggregated data reverses within subgroups, for example when conversion rates by channel move in the opposite direction to the overall rate because the mix of traffic changed. Khan Academy's free statistics and probability course covers the fundamentals for candidates who need a refresher.

## Theme 5: Dashboards and Visualisation

**Representative questions:**

- "Here is a dashboard. What would you change?"
- "Which chart would you use to show market share over time?"
- "How do you decide what goes on a dashboard?"
- "What is the difference between a measure and a dimension in Power BI or Tableau?"

**What strong answers contain.** Strong candidates start with the audience and decision: who uses the dashboard, how often, and what action it supports. They prefer a few key metrics with clear definitions over crowded pages. On chart choice, the Financial Times' Visual Vocabulary, published in its Chart Doctor repository, groups charts by the relationship you want to show, such as change over time, ranking, part-to-whole, distribution or correlation, which is a useful way to answer chart questions. The Storytelling with Data community and resources emphasise decluttering, focusing attention and writing clear titles that state the takeaway.

For tool-specific questions, candidates should be comfortable with basic modelling concepts in Power BI or Tableau: relationships between tables, measures versus columns or dimensions, filters and their scope, and performance basics. Microsoft Learn's Power BI documentation and Tableau's help pages are the official references.

## Theme 6: Metrics and Business Sense

**Representative questions:**

- "How would you define an active user for a banking app?"
- "Revenue dropped 10 percent last week. How would you investigate?"
- "Which three metrics would you track for a food delivery company?"
- "How would you measure the success of a new loyalty programme?"

**What strong answers contain.** Metric questions test structured thinking. For definitions, strong candidates ask what the metric will be used for, propose a definition, and discuss trade-offs such as time windows and which actions count.

For the revenue drop, a good answer follows a structure: confirm the data is correct (pipeline issues, tracking changes, late data); compare with seasonality and previous years; break revenue into components such as number of customers, orders per customer and average order value; segment by country, channel, product and device; check for internal changes such as pricing, releases or marketing; and check for external factors such as holidays, weather or competitor actions. Then prioritise hypotheses and say what data would confirm or reject each.

For new initiatives, strong candidates distinguish primary success metrics from guardrail metrics that should not get worse, and mention the challenge of measuring causal effects without a controlled experiment.

## Theme 7: Data Quality

**Representative questions:**

- "You find that two reports show different revenue numbers. What do you do?"
- "How do you check a new dataset before using it?"
- "What would you do if you found an error in a report that was already sent to management?"

**What strong answers contain.** Different numbers usually come from different definitions, filters, time zones, currencies, refund handling or data refresh times. Strong candidates trace both numbers back to their sources and definitions before deciding which is right.

Checking a new dataset includes row counts, date ranges, duplicates, missing values, value ranges, unexpected categories and reconciliation against a trusted total.

On errors already sent, the right answer is honesty: inform the stakeholder promptly, explain the impact, correct the report and fix the cause. Interviewers value integrity highly in analyst roles because decisions depend on trust in the numbers.

## Theme 8: Stakeholders and Communication

**Representative questions:**

- "Tell me about a time you explained a complex analysis to a non-technical audience."
- "A manager asks for a report you think will not answer their real question. What do you do?"
- "How do you prioritise when several teams ask for analyses at the same time?"

**What strong answers contain.** Specific examples from study projects, internships, part-time jobs or volunteering. Good answers show curiosity about the underlying question ("What decision will this support?"), the ability to propose alternatives respectfully and practical prioritisation based on impact, urgency and effort, ideally agreed with a manager.

## Theme 9: Privacy and Responsible Use

**Representative questions:**

- "Can you use customer data from the CRM for any analysis you like?"
- "How would you share a dataset containing personal data with another team?"

**What strong answers contain.** European employers increasingly expect analysts to understand GDPR basics: personal data should be used for specified purposes, minimised and protected; access should be limited to those who need it; and aggregated or pseudonymised data should be preferred when possible. Strong candidates say they would check with the data protection officer or privacy team when unsure.

## Take-Home Assignments

Take-home tasks typically provide a dataset and a set of questions. Strong submissions:

- answer the questions asked, clearly and early;
- state assumptions and data issues found;
- use simple, readable code or formulas;
- include a few well-chosen charts with descriptive titles;
- end with recommendations and limitations;
- respect the suggested time.

Presenting the results is often the real test. Start with the main finding, then show supporting evidence, then discuss limitations and next steps. Prepare for questions such as "What would you do with more time?" and "How confident are you in this result?"

## Practising With Public Data

If you lack work experience, public data is the best practice ground. National statistics offices such as CBS in the Netherlands and the EU's statistical office Eurostat publish open datasets on population, economy, labour markets, energy and more. Build two or three small projects: a cleaned dataset, a few SQL or pandas analyses, a dashboard and a one-page summary with recommendations. Structured courses such as the Google Data Analytics Certificate can provide a guided path, but projects you design yourself are usually more convincing in interviews.

## An Illustrative Case Walkthrough

To show how the pieces fit together, consider a typical live case: "Our online shop's conversion rate fell from 3.1 to 2.6 percent last month. Walk me through your analysis." A strong junior candidate might proceed like this.

First, clarify the metric. Is conversion measured per session or per visitor? Does it include app traffic? Did the tracking or definition change last month? Many apparent drops turn out to be measurement changes, such as a new cookie consent banner reducing tracked sessions or a tagging error on the checkout page.

Second, look at the components. Conversion is orders divided by sessions, so the drop could come from fewer orders, more sessions or both. If sessions rose sharply because of a new marketing campaign that attracted less-qualified traffic, conversion can fall even while orders grow. That distinction changes the story completely.

Third, segment. Compare conversion by channel, device, country, new versus returning customers and product category. If the drop is concentrated in mobile users on one browser, a technical issue is likely. If it is spread evenly, broader causes such as pricing or seasonality are more plausible.

Fourth, check the timeline. Did the drop start on a specific day that coincides with a site release, price change, stock problem or competitor promotion?

Fifth, prioritise and recommend. Summarise the most likely explanations, the evidence for each and what you would check next. Close with a clear, cautious recommendation, for example to fix a checkout bug for one browser immediately and monitor whether conversion recovers.

The interviewer is not looking for the "correct" cause, because there often is none in a hypothetical case. They want to see a structured, hypothesis-driven approach and clear communication. This walkthrough is illustrative, but its structure works for most "a metric changed" questions.

## Junior Versus Medior Expectations

Expectations differ by level. For junior roles, interviewers focus on fundamentals: correct SQL, basic statistics, clear charts, curiosity and willingness to learn. They accept that you may not know the company's tools yet. For medior roles, they expect independence: owning analyses end to end, choosing methods, managing stakeholders, maintaining data models and mentoring others informally. Medior candidates are often asked about trade-offs they made, analyses that changed a decision and how they handled conflicting requests. Knowing which level you are interviewing for helps you calibrate the depth of your answers.

## A Three-Week Preparation Plan

**Week 1: SQL and spreadsheets.** Practise joins, aggregation, window functions, pivot tables and lookups daily.

**Week 2: statistics and metrics.** Review descriptive statistics, confidence intervals, A/B testing basics and practise five metric case questions aloud.

**Week 3: projects and stories.** Finish one public-data project with a dashboard and summary. Prepare five stories about problem-solving, communication, mistakes and prioritisation.

## Questions to Ask the Employer

- Which tools does the team use daily?
- Who are the main stakeholders, and how do requests arrive?
- What share of the work is recurring reporting versus new analysis?
- How is data quality managed, and who owns the data models?
- How do analysts grow here, and what does a medior or senior analyst do differently?

The answers reveal whether the role is mostly report maintenance or genuine analysis, which matters for your development.

## What the Tools and Resources Show

**PostgreSQL documentation** covers SQL features commonly tested, including window functions.

**Microsoft Learn** and **Tableau help** document the BI tools most common in analyst roles.

**pandas documentation** covers data manipulation in Python.

**The FT Visual Vocabulary** and **Storytelling with Data** inform chart choice and presentation.

**Khan Academy** provides free statistics fundamentals.

**CBS** and **Eurostat** offer public data for practice projects.

**The GDPR** frames responsible use of personal data.

## Common Mistakes

**Writing SQL silently.** Talk through your reasoning and edge cases.

**Jumping to conclusions.** Check data quality before interpreting changes.

**Overloading charts.** One message per chart, with a clear title.

**Ignoring the business question.** Always connect analysis to a decision.

**Hiding mistakes.** Integrity matters more than perfection.

## Key Takeaways

- Data analyst interview questions cover SQL, spreadsheets, sometimes Python, statistics, visualisation, metrics, data quality, stakeholders and privacy.
- Structured thinking in metric and investigation questions is often decisive.
- Take-home assignments are judged on clarity, assumptions and recommendations as much as on code.
- Public data from sources such as CBS and Eurostat makes practical preparation possible without work experience.
- Ask questions that reveal what the analyst role really involves.

## Where to Start

Practise one SQL problem and one metric case question each day for three weeks, and build one public-data project with a dashboard. Then explore data analyst vacancies at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs). Employers hiring analysts can list their first vacancy free via info@onlyaijobs.eu.

## Frequently Asked Questions

### (Scenario: business graduate) Do I need Python for a junior data analyst job?
Not always. SQL and spreadsheets are more universal, but Python widens your options.

### (Scenario: career switcher from finance) Will my Excel experience count?
Yes, especially combined with SQL and a BI tool.

### (Scenario: candidate with a take-home task) How polished should my dashboard be?
Clear and correct matters more than visual polish. Focus on the questions asked.

### (Scenario: candidate who froze on a SQL question) Is one bad answer fatal?
Not necessarily. Explain your reasoning, ask for hints and show how you would check your work.

### (Scenario: employer) Can we list data analyst roles on OnlyAIJobs?
Yes. Your first vacancy is free via info@onlyaijobs.eu.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Do I need Python for a junior data analyst job?", "acceptedAnswer": {"@type": "Answer", "text": "Not always; SQL and spreadsheets are more universal, but Python widens options."}},
    {"@type": "Question", "name": "Will Excel experience count for a data analyst role?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, especially with SQL and a BI tool."}},
    {"@type": "Question", "name": "How polished should a take-home dashboard be?", "acceptedAnswer": {"@type": "Answer", "text": "Clear and correct matters more than polish."}},
    {"@type": "Question", "name": "Is one bad SQL answer fatal?", "acceptedAnswer": {"@type": "Answer", "text": "Not necessarily; explain reasoning and show how you would check your work."}},
    {"@type": "Question", "name": "Can we list data analyst roles on OnlyAIJobs?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; the first vacancy is free via info@onlyaijobs.eu."}}
  ]
}
</script>
