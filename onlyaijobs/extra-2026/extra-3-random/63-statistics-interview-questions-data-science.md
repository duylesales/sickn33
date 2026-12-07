---
Title: "Statistics Interview Questions for Data Science: Probability, Inference, Experiments and Regression Explained"
Keywords: statistics interview questions, data science statistics interview, probability interview questions, hypothesis testing interview, a/b testing interview questions, OnlyAIJobs
Buyer Stage: Decision
Target Persona: A (Student or recent graduate)
Content Format: Interview Guide
---

# Statistics Interview Questions for Data Science: Probability, Inference, Experiments and Regression Explained

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Statistics Interview Questions for Data Science: Probability, Inference, Experiments and Regression Explained",
  "description": "An interview guide to statistics interview questions for data science candidates: probability puzzles, distributions, sampling, hypothesis testing and p-values, confidence intervals, A/B tests, regression, causal reasoning, Bayesian thinking and how to answer clearly.",
  "author": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "publisher": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "datePublished": "2028-02-01",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://onlyaijobs.eu/blog/statistics-interview-questions-data-science"},
  "inLanguage": "en",
  "citation": [
    {"@type": "CreativeWork", "name": "American Statistical Association: Statement on Statistical Significance and P-Values", "url": "https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf"},
    {"@type": "CreativeWork", "name": "NIST/SEMATECH e-Handbook of Statistical Methods", "url": "https://www.itl.nist.gov/div898/handbook/"},
    {"@type": "CreativeWork", "name": "Seeing Theory (Brown University)", "url": "https://seeing-theory.brown.edu/"},
    {"@type": "CreativeWork", "name": "Khan Academy: Statistics and probability", "url": "https://www.khanacademy.org/math/statistics-probability"},
    {"@type": "CreativeWork", "name": "An Introduction to Statistical Learning", "url": "https://www.statlearning.com/"},
    {"@type": "CreativeWork", "name": "SciPy: Statistical functions (scipy.stats)", "url": "https://docs.scipy.org/doc/scipy/reference/stats.html"},
    {"@type": "CreativeWork", "name": "statsmodels documentation", "url": "https://www.statsmodels.org/stable/index.html"},
    {"@type": "CreativeWork", "name": "Royal Statistical Society", "url": "https://rss.org.uk/"},
    {"@type": "CreativeWork", "name": "American Statistical Association", "url": "https://www.amstat.org/"}
  ],
  "mentions": [
    {"@type": "Organization", "name": "OnlyAIJobs"},
    {"@type": "Thing", "name": "Statistics"},
    {"@type": "Thing", "name": "Probability"},
    {"@type": "Thing", "name": "Hypothesis testing"},
    {"@type": "Thing", "name": "A/B testing"},
    {"@type": "Thing", "name": "Regression"}
  ]
}
</script>

Many data science candidates prepare intensively for coding and machine learning questions, then stumble on a question that looks easy: "What does a p-value actually mean?" or "You flip a coin ten times and get eight heads. Is the coin biased?" Statistics questions expose understanding quickly, because they leave little room to hide behind library calls. An interviewer can tell within a minute whether a candidate reasons about uncertainty or simply reports numbers produced by software.

Statistics interview questions are especially common for product data scientist, experimentation, analytics, risk, healthcare and research-oriented roles, but they appear in some form in most data science interviews in Europe. This guide covers the main areas: probability, distributions, sampling, hypothesis testing, confidence intervals, experiments, regression, causal reasoning and Bayesian thinking. For each, it gives representative questions and explains what strong answers contain.

The questions are illustrative, written to reflect common patterns rather than taken from any employer. The goal is not to memorise answers but to practise the reasoning that interviewers are listening for.

## Why Interviewers Test Statistics

Data scientists make claims under uncertainty every day: this campaign increased sales, this feature reduces churn, this model is better than the old one. Each claim depends on statistical reasoning about variation, sampling, bias and confounding. Mistakes are expensive: shipping a change that does not work, cancelling one that does, or misleading management with a spurious trend. Interviewers test statistics to see whether you will make those mistakes.

They also test communication. Statistics is full of concepts that are routinely misexplained, and explaining them correctly in plain language is a strong signal of seniority.

## Theme 1: Probability

**Representative questions:**

- "You roll two dice. What is the probability the sum is 7?"
- "A test for a rare disease is 99 percent accurate. A person tests positive. What is the probability they have the disease?"
- "What is the expected number of coin flips to get the first head?"
- "Explain independence and conditional probability with an example."

**What strong answers contain.** For dice, enumerate: six of the 36 equally likely outcomes sum to 7, so the probability is 1/6. For the disease test, strong candidates immediately ask for the base rate and false positive rate, then apply Bayes' theorem. With a low prevalence, most positives can be false positives even for an accurate test. Explaining this with natural frequencies, for example "out of 10,000 people, how many are sick and test positive, and how many are healthy and test positive", is clearer than formulas alone.

For the coin, the number of flips until the first head follows a geometric distribution with expected value 1/p, so 2 for a fair coin. For conditional probability, a good example is the probability that a customer churns given that they contacted support, compared with the overall churn rate.

Brown University's Seeing Theory offers interactive visual explanations of probability concepts that are useful for building intuition before interviews.

## Theme 2: Distributions

**Representative questions:**

- "When would you model data with a Poisson distribution?"
- "What is the central limit theorem and why does it matter?"
- "How would you check whether data is normally distributed?"
- "What distribution would you expect for order values in an online shop?"

**What strong answers contain.** Poisson distributions model counts of events in a fixed interval when events occur independently at a constant rate, such as calls arriving at a contact centre per minute. Binomial distributions model the number of successes in a fixed number of trials. Strong candidates mention overdispersion: real count data often varies more than Poisson assumes.

The central limit theorem says that the distribution of sample means approaches normality as sample size grows, under fairly general conditions, which justifies many tests and intervals even when individual observations are not normal. Strong candidates add that convergence can be slow for heavily skewed data.

Checking normality can use histograms, Q-Q plots and formal tests, with the caveat that formal tests reject trivial deviations in large samples. The NIST/SEMATECH e-Handbook of Statistical Methods is a free, practical reference on exploratory data analysis and distribution checks.

Order values are typically right-skewed, with many small orders and a long tail of large ones, so medians, log transformations or robust methods may be appropriate.

## Theme 3: Sampling and Bias

**Representative questions:**

- "What is selection bias? Give an example from product analytics."
- "What is survivorship bias?"
- "How would you sample customers for a satisfaction survey?"

**What strong answers contain.** Selection bias occurs when the data analysed is not representative of the population of interest, for example analysing feature usage only among users who opted into a beta programme. Survivorship bias occurs when only "surviving" cases are observed, such as studying only companies still in business. Strong candidates propose random or stratified sampling, discuss non-response bias and suggest weighting when response rates differ across groups.

## Theme 4: Hypothesis Testing and P-Values

**Representative questions:**

- "Explain a p-value to a product manager."
- "What are type I and type II errors?"
- "What is statistical power and how do you increase it?"
- "You ran 20 tests and one is significant at 5 percent. What do you conclude?"

**What strong answers contain.** The American Statistical Association's statement on statistical significance and p-values is the best single reference for this theme. It explains that p-values can indicate how incompatible data are with a specified statistical model, but they do not measure the probability that the studied hypothesis is true, nor the size or importance of an effect, and that decisions should not rest solely on whether a p-value passes a threshold.

A good plain-language explanation: "If there were truly no difference, a result at least as extreme as ours would occur with probability p. A small p-value suggests the data are hard to reconcile with no difference, but it does not tell us how big or important the difference is."

Type I errors are false positives, rejecting a true null hypothesis; type II errors are false negatives. Power is the probability of detecting an effect of a given size if it exists. It increases with sample size, effect size and lower variance, and decreases with stricter significance thresholds.

For 20 tests, strong candidates recognise multiple comparisons: with 20 independent tests at 5 percent, one false positive is expected by chance. Remedies include pre-registering a primary metric, correction methods such as Bonferroni or false discovery rate control, and replication.

## Theme 5: Confidence Intervals

**Representative questions:**

- "What does a 95 percent confidence interval mean?"
- "How does the interval change if the sample size quadruples?"
- "When would you use a bootstrap?"

**What strong answers contain.** A 95 percent confidence interval comes from a procedure that, over repeated samples, captures the true parameter 95 percent of the time. Strong candidates avoid saying "there is a 95 percent probability the true value lies in this specific interval", which is a common but incorrect frequentist interpretation, while acknowledging that Bayesian credible intervals do support that kind of statement under their assumptions.

Interval width scales roughly with one over the square root of sample size, so quadrupling the sample roughly halves the width. The bootstrap resamples observed data with replacement to estimate the sampling distribution of a statistic, useful when analytic formulas are complex or assumptions doubtful, such as for medians or ratios.

## Theme 6: A/B Testing and Experiments

**Representative questions:**

- "How would you design an A/B test for a new checkout page?"
- "How long should the test run?"
- "Why is peeking at results a problem?"
- "What if the test shows higher conversion but lower average order value?"
- "What is a guardrail metric?"

**What strong answers contain.** Design starts with a hypothesis and a primary metric, then randomisation unit (user, session, store), sample size from a power calculation based on the minimum detectable effect, duration covering weekly cycles, and guardrail metrics such as revenue per user, error rates or complaint rates that must not deteriorate.

Peeking, repeatedly checking significance and stopping when it looks good, inflates false positive rates. Remedies include fixed horizons or sequential testing methods designed for continuous monitoring.

For conflicting metrics, strong candidates look at revenue per visitor as an overall measure, segment results and consider business priorities rather than declaring a winner on one metric.

Strong candidates also mention novelty effects, network effects where users influence each other, sample ratio mismatch as a sign of randomisation problems and the importance of checking that the experiment was implemented correctly before reading results. Our separate guide on experimentation skills explores these issues further.

## Theme 7: Regression

**Representative questions:**

- "Interpret the coefficient of a variable in a linear regression."
- "What assumptions does linear regression make?"
- "What is multicollinearity and why does it matter?"
- "When would you use logistic regression?"
- "What does R-squared tell you, and what does it not tell you?"

**What strong answers contain.** A coefficient represents the expected change in the outcome for a one-unit change in the variable, holding other included variables constant. Assumptions include linearity, independent errors, constant variance and, for inference, approximately normal errors. Strong candidates explain how to check assumptions with residual plots and what to do when they fail, such as transformations or robust standard errors.

Multicollinearity inflates the variance of coefficient estimates and makes individual coefficients unstable, though predictions may remain fine. Logistic regression models binary outcomes via log-odds. R-squared measures the share of variance explained in the sample, but not whether the model is causal, correct or useful out of sample.

*An Introduction to Statistical Learning* covers regression clearly, and the statsmodels library provides regression output with standard errors and diagnostics that interviewers sometimes ask candidates to interpret.

## Theme 8: Causal Reasoning

**Representative questions:**

- "Users who use feature X retain better. Should we push everyone to use X?"
- "What is a confounder?"
- "How would you estimate the effect of a policy without an experiment?"

**What strong answers contain.** Correlation between feature use and retention may reflect that engaged users both use X and retain better. A confounder affects both treatment and outcome. Without experiments, methods include difference-in-differences, regression discontinuity, instrumental variables, matching and synthetic controls, each with assumptions that must be argued. Strong candidates state assumptions explicitly and suggest validating with an experiment where possible. Our guide to causal inference skills goes deeper.

## Theme 9: Bayesian Thinking

**Representative questions:**

- "What is the difference between frequentist and Bayesian approaches?"
- "How would you estimate a conversion rate for a product with only 20 visitors?"

**What strong answers contain.** Frequentist methods treat parameters as fixed and reason about repeated sampling; Bayesian methods treat parameters as uncertain and update prior beliefs with data to obtain posterior distributions. For small samples, a Bayesian approach with a sensible prior, for example based on similar products, can stabilise estimates. Strong candidates mention that priors must be justified and that results should be checked for sensitivity to the prior.

## Theme 10: Statistics in Code

Some interviews ask you to run or interpret tests in code. Candidates should know how to perform common tests and compute intervals with SciPy's statistical functions and to fit and interpret regression models with statsmodels. Interviewers may ask you to simulate: for example, estimate a probability by simulation or demonstrate the central limit theorem with random samples. Simulation is a powerful way to check reasoning when formulas are uncertain.

## How Statistics Questions Differ by Role

The weight of statistics in an interview depends on the role. **Product and experimentation data scientists** face the deepest questions on A/B testing, power, sequential testing, metric design and causal inference, because their main job is deciding whether changes work. **Analytics roles** emphasise descriptive statistics, sampling, interpretation of trends and communication. **Machine learning engineers** are asked fewer classical inference questions but more about evaluation, variance of metrics and uncertainty in model performance. **Risk, actuarial and healthcare roles** often go deeper into distributions, survival analysis, generalised linear models and regulatory expectations around validation. **Research roles** may include questions on experimental design, mixed models or Bayesian hierarchical models.

Reading the job description carefully, and asking the recruiter which topics the interview will cover, lets you focus preparation where it matters most.

## An Illustrative Walkthrough: The Biased Coin

Consider the classic question: "You flip a coin ten times and get eight heads. Is it biased?" A strong candidate might answer like this. Under the null hypothesis of a fair coin, the number of heads follows a binomial distribution with ten trials and probability one half. The probability of eight or more heads is the sum of the probabilities for eight, nine and ten heads, which is 56 out of 1,024, roughly 5.5 percent. A two-sided test, counting equally extreme results in the other direction, doubles this to about 11 percent. So with ten flips, the evidence is not strong enough to conclude the coin is biased at conventional thresholds, but it is suggestive. The candidate then adds the practical point: ten flips is a small sample; to detect a modest bias reliably, you would need many more flips, and a power calculation could tell you how many. Finally, they might note that a Bayesian approach would express the result as an updated belief about the coin's probability of heads, given a prior. This walkthrough is illustrative, but it shows the pattern interviewers like: a model, a calculation, an interpretation, a limitation and a next step.

## How to Answer Statistics Questions Well

1. **Restate the question** and clarify assumptions.
2. **Reason out loud**, step by step.
3. **Use simple numbers** or natural frequencies when explaining.
4. **State limitations**, such as assumptions or data quality concerns.
5. **Connect to decisions**: what would you recommend?

If you get stuck on a calculation, explain the approach and estimate roughly. Interviewers value correct reasoning with approximate arithmetic more than silent attempts at exact answers.

## A Three-Week Preparation Plan

**Week 1: probability and distributions.** Work through Seeing Theory and Khan Academy units; solve ten probability puzzles by hand and verify with simulation.

**Week 2: inference and experiments.** Read the ASA p-value statement; design three A/B tests in writing, including power calculations and guardrails.

**Week 3: regression and causality.** Fit and interpret models in statsmodels; practise explaining confounding with examples from your own projects.

## What the Statistical Sources Show

**The American Statistical Association's p-value statement** clarifies what p-values do and do not mean.

**The NIST/SEMATECH e-Handbook** provides practical guidance on exploratory analysis and statistical methods.

**Seeing Theory** and **Khan Academy** offer accessible foundations in probability and statistics.

***An Introduction to Statistical Learning*** covers regression and related methods.

**SciPy** and **statsmodels** documentation support statistics in code.

**The Royal Statistical Society** and **the American Statistical Association** are professional bodies that publish guidance and resources for statisticians and data scientists.

## Common Mistakes

**Misinterpreting p-values.** Know the correct interpretation by heart.

**Ignoring base rates.** Bayes' theorem questions test this directly.

**Forgetting multiple comparisons.** Many tests produce false positives.

**Confusing statistical and practical significance.** Always discuss effect size.

**Claiming causation from correlation.** Name confounders and propose designs.

## Key Takeaways

- Statistics interview questions test probability, distributions, sampling, testing, intervals, experiments, regression, causality and Bayesian thinking.
- The ASA statement on p-values is essential reading.
- Strong answers reason aloud, use simple numbers, state assumptions and connect to decisions.
- Simulation is a useful tool for checking reasoning.
- Communication of uncertainty is as important as calculation.

## Where to Start

Solve one probability problem and explain one inference concept aloud every day for three weeks, then design two complete A/B tests in writing. When you are ready, explore data science vacancies at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs). Employers hiring statistically strong data scientists can list their first vacancy free via info@onlyaijobs.eu.

## Frequently Asked Questions

### (Scenario: computer science graduate) How much statistics do I need for a data science interview?
Enough to handle probability, testing, intervals, A/B tests and regression interpretation confidently.

### (Scenario: candidate who forgets formulas) Is it acceptable to derive or simulate instead?
Yes. Reasoning and simulation often impress more than memorised formulas.

### (Scenario: product data scientist candidate) Which topic is most important?
A/B testing and experiment design, including power and pitfalls such as peeking.

### (Scenario: candidate asked about Bayesian methods) Do I need to know Bayesian statistics?
Basic concepts help; deep expertise is needed only for specialised roles.

### (Scenario: employer) Can we list data science roles on OnlyAIJobs?
Yes. Your first vacancy is free via info@onlyaijobs.eu.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "How much statistics do I need for a data science interview?", "acceptedAnswer": {"@type": "Answer", "text": "Enough for probability, testing, intervals, A/B tests and regression interpretation."}},
    {"@type": "Question", "name": "Can I derive or simulate instead of recalling formulas?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; reasoning and simulation are valued."}},
    {"@type": "Question", "name": "Which statistics topic matters most for product data scientists?", "acceptedAnswer": {"@type": "Answer", "text": "A/B testing and experiment design."}},
    {"@type": "Question", "name": "Do I need Bayesian statistics for data science interviews?", "acceptedAnswer": {"@type": "Answer", "text": "Basic concepts help; deep expertise only for specialised roles."}},
    {"@type": "Question", "name": "Can we list data science roles on OnlyAIJobs?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; the first vacancy is free via info@onlyaijobs.eu."}}
  ]
}
</script>
