---
Title: "Coding Interview for Data Scientists: What Gets Tested and How to Prepare"
Keywords: coding interview for data scientists, data science coding interview, python interview data scientist, pandas interview questions, live coding data science, OnlyAIJobs
Buyer Stage: Decision
Target Persona: A (Student or recent graduate)
Content Format: Interview Guide
---

# Coding Interview for Data Scientists: What Gets Tested and How to Prepare

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Coding Interview for Data Scientists: What Gets Tested and How to Prepare",
  "description": "A preparation guide to the coding interview for data scientists: the formats companies use, what is tested in Python, data manipulation, algorithms, statistics and ML implementation, how live coding is scored and a four-week preparation plan.",
  "author": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "publisher": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "datePublished": "2028-01-04",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://onlyaijobs.eu/blog/coding-interview-data-scientists"},
  "inLanguage": "en",
  "citation": [
    {"@type": "CreativeWork", "name": "HackerRank", "url": "https://www.hackerrank.com/"},
    {"@type": "CreativeWork", "name": "Kaggle", "url": "https://www.kaggle.com/"},
    {"@type": "CreativeWork", "name": "scikit-learn documentation", "url": "https://scikit-learn.org/stable/"},
    {"@type": "CreativeWork", "name": "PyTorch documentation", "url": "https://pytorch.org/docs/stable/index.html"},
    {"@type": "CreativeWork", "name": "Modern SQL", "url": "https://modern-sql.com/"},
    {"@type": "CreativeWork", "name": "Stack Overflow Developer Survey 2024", "url": "https://survey.stackoverflow.co/2024/"},
    {"@type": "CreativeWork", "name": "US OPM: Structured Interviews", "url": "https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/"},
    {"@type": "CreativeWork", "name": "GitHub", "url": "https://github.com/"}
  ],
  "mentions": [
    {"@type": "Organization", "name": "OnlyAIJobs"},
    {"@type": "Thing", "name": "Python"},
    {"@type": "Thing", "name": "pandas"},
    {"@type": "Thing", "name": "Live coding interviews"},
    {"@type": "Thing", "name": "Take-home assignments"},
    {"@type": "Thing", "name": "Algorithms and data structures"}
  ]
}
</script>

Data scientists often feel caught between two worlds in coding interviews. Some companies test them like software engineers, with algorithm puzzles on arrays and graphs. Others ask for practical data manipulation in pandas or SQL. Some give a take-home assignment that resembles real work, and a few ask candidates to implement a machine learning algorithm from scratch. Without knowing which format to expect, preparation feels endless.

This guide maps the landscape of the coding interview for data scientists in European companies: the formats, what each tests, how live coding is scored, and how to prepare efficiently in about four weeks. It is written mainly for graduates and early-career candidates, but experienced data scientists switching companies will find the structure useful as well.

## The Main Formats

| Format | What it tests | Typical length |
|---|---|---|
| Online assessment | Basic programming, sometimes SQL, often auto-graded | 60-120 minutes |
| Live coding: data manipulation | pandas or SQL on a realistic dataset | 45-60 minutes |
| Live coding: algorithms | Data structures and algorithms in Python | 45-60 minutes |
| ML implementation | Implementing an algorithm or metric from scratch | 45-60 minutes |
| Take-home assignment | End-to-end analysis or modelling | Several hours to a few days |
| Pair programming | Collaborative problem-solving on realistic code | 60-90 minutes |

Ask your recruiter which formats apply. Most recruiters will tell you the format and language, and sometimes share preparation materials. Asking is normal and shows professionalism.

## Online Assessments

Many larger employers start with automated tests on platforms such as HackerRank. These usually include a few programming problems, sometimes SQL questions and occasionally multiple-choice questions on statistics. Practise on such platforms so the environment feels familiar: reading input, handling edge cases and passing hidden test cases. Time management matters; solve easier problems first and do not get stuck on one question.

## Python Fundamentals

Regardless of format, interviewers expect fluent Python. Core topics include:

- **Data types**: lists, dictionaries, sets, tuples, strings and their common methods.
- **Control flow**: loops, comprehensions, conditionals.
- **Functions**: arguments, default values, return values, lambda functions.
- **Error handling**: try and except, validating inputs.
- **Classes**: basic object-oriented programming, useful for ML implementation tasks.
- **Standard library**: collections such as Counter and defaultdict, itertools, math, datetime.
- **Complexity awareness**: understanding why a nested loop over large lists is slow, and when a dictionary or set lookup helps.

Being comfortable with these lets you focus on the problem rather than syntax during the interview.

## Data Manipulation With pandas

Data manipulation is the most common coding task for data scientists. Interviewers provide one or more tables, often transactions, users and events, and ask questions such as:

- Compute the number of active users per week.
- Find the top three products by revenue in each category.
- Calculate the retention rate of users who signed up in January.
- Join two tables and identify records with missing matches.
- Compute a rolling seven-day average of sales.
- Pivot data from long to wide format.

Key pandas skills include filtering, groupby with aggregation, merge and join types, handling missing values, datetime operations, window functions with rolling and shift, sorting and ranking, and reshaping with pivot and melt. Practise explaining each step as you code. Many of these questions can also be asked in SQL, so being able to switch between the two is valuable.

## SQL in Coding Rounds

Some companies include SQL in coding rounds rather than a separate SQL interview. Expect joins, aggregations, subqueries, common table expressions and window functions. Resources such as Modern SQL explain advanced features like window functions clearly. Write readable queries with clear aliases, and talk through how you would verify results.

## Algorithms and Data Structures

Not every data science interview includes algorithm questions, but many technology companies do, especially for ML engineer and data scientist roles in product teams. Common topics at an accessible level include:

- arrays and strings: two pointers, sliding window;
- hash maps: counting, grouping, deduplication;
- sorting and searching: binary search;
- stacks and queues;
- basic recursion;
- simple graph traversal: breadth-first and depth-first search;
- heaps for top-k problems.

Data science interviews rarely go as deep as software engineering interviews into dynamic programming or complex graph algorithms, but medium-difficulty problems are common. Focus on patterns rather than memorising specific problems.

## Implementing ML From Scratch

Some interviews ask you to implement a simple algorithm or metric without libraries, to test understanding. Common tasks include:

- linear regression with gradient descent;
- logistic regression with gradient descent;
- k-means clustering;
- k-nearest neighbours;
- a decision tree split based on Gini impurity or entropy;
- evaluation metrics: precision, recall, F1, AUC, RMSE;
- train-test split and cross-validation logic.

Practise writing these with NumPy, keeping code clean and testing on small examples. Understanding how libraries such as scikit-learn implement these algorithms, by reading their documentation and user guides, deepens your explanations. For deep learning roles, you may be asked to write a simple training loop in PyTorch.

## Statistics in Code

Some coding tasks combine programming with statistics: simulating a coin flip experiment, computing a confidence interval by bootstrapping, running a permutation test, or calculating the sample size for an A/B test. These tasks test whether you can translate statistical ideas into working code. Practise writing small simulations; they are also useful for checking your statistical intuition.

## Take-Home Assignments

Take-home assignments give you a dataset and a problem, such as predicting churn or analysing an experiment, and ask for code and a short report. Employers assess:

- problem framing and assumptions;
- data cleaning and exploration;
- appropriate modelling or analysis;
- evaluation and interpretation;
- code quality and reproducibility;
- clarity of communication.

Respect the suggested time limit. Employers usually prefer a clear, well-documented solution with sensible choices over an over-engineered one. Include a README explaining how to run the code, your approach, results, limitations and what you would do with more time. If you publish practice projects on GitHub, the same habits make your portfolio stronger.

If an assignment seems to require excessive unpaid work, it is reasonable to ask about scope or to decline politely.

## How Live Coding Is Scored

Interviewers in structured processes, following principles like those in the US Office of Personnel Management's guidance on structured interviews, typically score candidates on a few dimensions:

| Dimension | What strong looks like |
|---|---|
| Problem understanding | Clarifies requirements and edge cases before coding |
| Approach | Explains a plan, considers alternatives |
| Correctness | Produces working code, tests with examples |
| Code quality | Readable names, sensible structure |
| Efficiency | Awareness of complexity, improves when needed |
| Communication | Thinks aloud, responds to hints |

A partially complete solution with excellent communication often scores better than a complete solution delivered in silence.

## The Live Coding Routine

Use a consistent routine:

1. **Restate the problem** and confirm inputs and outputs.
2. **Ask about edge cases**: empty inputs, duplicates, missing values, large sizes.
3. **Describe your approach** before coding, including a simple version first.
4. **Write the code**, narrating key decisions.
5. **Test with examples**, including edge cases.
6. **Discuss complexity and improvements.**

Practising this routine until it is automatic reduces anxiety and keeps you structured under pressure.

## Using AI Assistants and Tools

The Stack Overflow Developer Survey 2024 showed that many developers use AI tools in their work. Policies on AI assistants in interviews vary. Many live interviews prohibit them; some take-home assignments allow them with disclosure; a few employers explicitly test how candidates use AI tools. Always ask about the policy and follow it. Using AI tools when they are not allowed is likely to disqualify you if discovered, and it hides the skills interviewers need to see.

## A Four-Week Preparation Plan

**Week 1: Python and pandas fundamentals.** Review core Python, then complete daily pandas exercises on realistic datasets, for example from Kaggle.

**Week 2: SQL and algorithms.** Alternate SQL window function practice with easy and medium algorithm problems on hash maps, sorting and two pointers.

**Week 3: ML implementation and statistics.** Implement linear regression, logistic regression, k-means and evaluation metrics from scratch. Write small statistical simulations.

**Week 4: Mock interviews and review.** Do at least three timed mock interviews with a friend or mentor. Review weak areas and practise explaining your code aloud.

Adjust the plan based on the formats your target companies use.

## Practice Problems

1. Given a table of user events, compute daily active users and seven-day rolling average.
2. Find the second most frequent word in a list of strings, handling ties.
3. Given purchase data, identify customers who bought in three consecutive months.
4. Implement precision and recall for multi-class predictions.
5. Implement k-means for two-dimensional points with a fixed number of iterations.
6. Given a list of intervals, merge overlapping ones.
7. Simulate an A/B test and estimate statistical power for a given effect size.
8. Join orders and customers, and find customers with no orders in the last 90 days.

## Advice for Graduates

Graduates often worry that their coding is not production-grade. Interviewers for junior roles focus on fundamentals, clarity and learning ability. University projects, thesis code and Kaggle notebooks provide practice material. Clean up a few projects, add tests and documentation, and you will have both practice and portfolio material.

## A Walkthrough: A Typical pandas Retention Question

Consider a common prompt: "Given a table of user sign-ups and a table of logins, compute the share of users who logged in at least once during their second week after sign-up, by sign-up month."

A strong candidate starts by clarifying. What counts as week two: days 7 to 13 after sign-up? Are timestamps in one time zone? Can a user appear in logins without a sign-up record? Should users who signed up too recently to complete week two be excluded? These questions matter because each changes the result.

Next, the candidate outlines a plan aloud: merge logins with sign-ups on user ID, compute days since sign-up for each login, flag logins within days 7 to 13, aggregate to one flag per user, merge back to all sign-ups so users without logins count as not retained, exclude users whose second week is incomplete, then group by sign-up month and compute the mean of the flag.

While coding, the candidate names variables clearly, checks intermediate shapes and prints a few rows to verify. They note that a left join from sign-ups is essential; an inner join would silently drop users who never logged in and inflate retention. After producing the result, they sanity-check it: are rates between zero and one, and do the numbers look plausible? Finally, they discuss how the same logic would look in SQL with a common table expression and a window or conditional aggregate.

This walkthrough shows what interviewers value: clarification, a plan, attention to joins and edge cases, verification and communication. The specific syntax matters less.

## Code Quality Habits That Interviewers Notice

Even in a 45-minute interview, small habits signal professional maturity:

- **Meaningful names**, such as `signup_month` rather than `x2`.
- **Small functions** for repeated logic.
- **Comments only where they add value**, for example explaining an assumption.
- **Avoiding unnecessary loops** in pandas when vectorised operations are clearer and faster.
- **Checking assumptions in code**, for example asserting that a key is unique before merging.
- **Consistent formatting**, which makes code easier to follow on a shared screen.

These habits also make take-home assignments and portfolio projects more convincing.

## How Formats Differ by Employer Type in Europe

**Large technology companies and scale-ups** often use online assessments followed by live coding with algorithms and data manipulation, plus ML system design for senior roles.

**Banks and insurers** frequently emphasise SQL, data manipulation and statistics, sometimes with take-home case studies, and may add questions on model validation.

**Consultancies** may combine coding tasks with business case exercises, testing how quickly candidates can produce insights.

**Start-ups** often prefer practical tasks, such as a short take-home or a pairing session on their actual codebase, and value breadth.

**Public sector and research organisations** may rely more on portfolio review and technical discussions than on timed coding.

Knowing these tendencies helps you allocate preparation time, but always confirm with the recruiter.

## Pair Programming Rounds

Some companies replace classic live coding with pair programming, where you and an engineer work together on a realistic problem, often in an existing codebase. These rounds assess collaboration as much as coding: how you read unfamiliar code, ask questions, accept suggestions and divide work. Treat the interviewer as a teammate. Read the code before changing it, discuss options, write tests where appropriate and be open about what you do not know. Candidates who try to impress by working silently and quickly often score lower than those who collaborate well.

## After the Interview

Write down the questions you were asked and how you answered while your memory is fresh. Note what went well and what you would improve. If you receive feedback, use it to adjust your preparation. If you are rejected, consider politely asking for feedback; not all companies provide it, but some do, and it can be valuable. Each interview is practice for the next.

## Managing Interview Anxiety

Live coding is stressful for almost everyone, including experienced engineers. Anxiety narrows attention and makes simple mistakes more likely. Practical techniques help. Simulate interview conditions during practice, with a timer and someone watching, so the real interview feels familiar. Prepare an opening routine, such as restating the problem and writing down inputs and outputs, which gives you a calm first few minutes. If your mind goes blank, say so briefly and return to a small concrete example; working through an example by hand often reveals the approach. Remember that interviewers usually want you to succeed and that hints are part of the process, not a sign of failure. Sleep, food and a quiet space before the interview matter more than last-minute cramming.

## Accessibility and Adjustments

Candidates with disabilities, including dyslexia, ADHD or anxiety disorders, can ask employers for reasonable adjustments, such as extra time, a written copy of the problem, a familiar coding environment or breaks. Many European employers have processes for this, and asking does not need to reveal more than necessary. Requesting adjustments early, through the recruiter, gives the company time to arrange them.

## What Platforms and Practitioners Show

**HackerRank** represents the online assessment platforms many employers use for screening.

**Kaggle** offers datasets and notebooks for practising data manipulation and modelling.

**scikit-learn** and **PyTorch documentation** explain the algorithms and training loops candidates may implement.

**Modern SQL** explains advanced SQL features such as window functions.

**The Stack Overflow Developer Survey 2024** shows how common AI tool use has become, which shapes interview policies.

**The US OPM guidance on structured interviews** reflects how structured scoring makes technical interviews fairer.

**GitHub** is where candidates publish portfolio code that complements interview performance.

## Common Mistakes

**Coding before understanding.** Clarify first.

**Silence.** Interviewers cannot score your thinking if you do not share it.

**Ignoring edge cases.** Empty inputs and missing values are classic traps.

**Over-engineering take-homes.** Clear and sound beats complex.

**Not testing.** Run through examples before declaring completion.

## Key Takeaways

- The coding interview for data scientists ranges from pandas and SQL tasks to algorithms, ML implementation and take-homes.
- Ask the recruiter which formats apply, then prepare accordingly.
- Use a consistent live coding routine: clarify, plan, code, test, improve.
- Communication and correctness matter more than speed.
- A focused four-week plan covers most formats.

## Where to Start

Ask your recruiter about the coding format, then complete one pandas exercise and one algorithm problem daily for a week, explaining your solutions aloud. When you are ready, explore data science vacancies at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs). Employers can list their first vacancy free via info@onlyaijobs.eu.

## Frequently Asked Questions

### (Scenario: statistics graduate) Do data scientists need to study algorithms like software engineers?
Usually to a lesser depth. Focus on common patterns such as hash maps, sorting and two pointers, and check the company's interview format.

### (Scenario: candidate who prefers R) Can I use R in coding interviews?
Some companies allow it, but Python is far more common. Ask the recruiter.

### (Scenario: candidate with a long take-home) How much time should I spend on a take-home?
Respect the suggested limit, document what you would do with more time, and ask about scope if the task seems excessive.

### (Scenario: nervous candidate) What if I get stuck during live coding?
Explain where you are stuck, try a simpler version and accept hints gracefully. Interviewers assess problem-solving, not perfection.

### (Scenario: employer) Can we list data science roles on OnlyAIJobs?
Yes. Your first vacancy is free via info@onlyaijobs.eu.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Do data scientists need to study algorithms like software engineers?", "acceptedAnswer": {"@type": "Answer", "text": "Usually to a lesser depth; focus on common patterns and check the company's format."}},
    {"@type": "Question", "name": "Can I use R in data science coding interviews?", "acceptedAnswer": {"@type": "Answer", "text": "Sometimes, but Python is more common; ask the recruiter."}},
    {"@type": "Question", "name": "How much time should I spend on a take-home assignment?", "acceptedAnswer": {"@type": "Answer", "text": "Respect the suggested limit and document what you would do with more time."}},
    {"@type": "Question", "name": "What if I get stuck during live coding?", "acceptedAnswer": {"@type": "Answer", "text": "Explain where you are stuck, try a simpler version and accept hints."}},
    {"@type": "Question", "name": "Can we list data science roles on OnlyAIJobs?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; the first vacancy is free via info@onlyaijobs.eu."}}
  ]
}
</script>
