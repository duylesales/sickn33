---
Title: "A/B Testing Interview Questions: What Data Scientists Get Asked and How to Answer"
Keywords: a/b testing interview questions, experimentation interview questions, ab test data scientist interview, statistical significance interview, online experiments interview prep
Buyer Stage: Consideration
Target Persona: B (Experienced AI or ML engineer)
Content Format: Skills Guide
---

# A/B Testing Interview Questions: What Data Scientists Get Asked and How to Answer

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "A/B Testing Interview Questions: What Data Scientists Get Asked and How to Answer",
  "description": "A practical guide to A/B testing interview questions for data scientists and analysts: fundamentals, experiment design, sample size and power, metrics, analysis and interpretation, pitfalls such as peeking and multiple testing, advanced topics such as variance reduction and network effects, with model answers and preparation tips.",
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
  "datePublished": "2028-05-06",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/ab-testing-interview-questions"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "A/B testing"
    },
    {
      "@type": "Thing",
      "name": "Online controlled experiments"
    },
    {
      "@type": "Thing",
      "name": "Data science interviews"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "Kohavi, Tang and Xu: Trustworthy Online Controlled Experiments",
      "url": "https://experimentguide.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "Statsmodels documentation",
      "url": "https://www.statsmodels.org/stable/index.html"
    },
    {
      "@type": "CreativeWork",
      "name": "An Introduction to Statistical Learning",
      "url": "https://www.statlearning.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "Python documentation",
      "url": "https://docs.python.org/3/"
    },
    {
      "@type": "CreativeWork",
      "name": "Harvard Business Review",
      "url": "https://hbr.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "Regulation (EU) 2016/679 (GDPR)",
      "url": "https://eur-lex.europa.eu/eli/reg/2016/679/oj"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "Statistical power"
    },
    {
      "@type": "Thing",
      "name": "p-values"
    },
    {
      "@type": "Thing",
      "name": "Confidence intervals"
    },
    {
      "@type": "Thing",
      "name": "Sample ratio mismatch"
    },
    {
      "@type": "Thing",
      "name": "CUPED"
    },
    {
      "@type": "Thing",
      "name": "Network effects"
    }
  ]
}
</script>

Experimentation is central to data science in product companies, e-commerce, marketplaces, fintech and many other sectors. Teams use A/B tests to decide which features to launch, which designs work, which prices to set and which algorithms perform best. It is no surprise that A/B testing interview questions appear in almost every hiring process for product data scientists, analysts and decision scientists, and often for ML engineers working on recommendation or ranking systems.

These questions range from basics, such as explaining a p-value, to design questions, such as choosing a randomisation unit, to tricky scenarios, such as interpreting conflicting metrics or handling network effects. Interviewers want to see that you understand the statistics, can design sound experiments, know the common pitfalls and can make practical decisions with imperfect results.

This guide covers the most common A/B testing interview questions, grouped by topic, with guidance on strong answers, plus preparation tips. Kohavi, Tang and Xu's book on trustworthy online controlled experiments is the most widely recommended reference for this topic and underpins much of what follows.

## Fundamentals

**What is an A/B test, and why use one?** An A/B test randomly assigns units, usually users, to a control group and one or more treatment groups, and compares outcomes. Randomisation ensures that, on average, groups are comparable, so differences in outcomes can be attributed to the treatment rather than to other factors. This makes A/B tests the most reliable way to measure causal effects of product changes.

**What is a p-value?** The probability of observing a result at least as extreme as the one observed, assuming the null hypothesis of no effect is true. It is not the probability that the null hypothesis is true, nor the probability that the result is due to chance. Interviewers often check whether candidates avoid these common misinterpretations.

**What is a confidence interval?** A range of values constructed so that, across repeated experiments, a given percentage of such intervals would contain the true effect. In practice, it shows the plausible size of the effect, which is more informative than a significance verdict alone.

**What are type I and type II errors?** A type I error is concluding there is an effect when there is none, a false positive, controlled by the significance level. A type II error is missing a real effect, a false negative, related to statistical power.

**What is statistical power?** The probability of detecting an effect of a given size if it exists. Power depends on sample size, effect size, metric variance and significance level. Underpowered experiments often fail to detect real effects and, when they do find significant results, tend to overestimate effect sizes.

## Experiment Design

**How do you choose the randomisation unit?** Usually the user, because user-level randomisation keeps the experience consistent and aligns with user-level metrics. Alternatives include sessions, page views, devices, stores, regions or time periods. The unit must match how the treatment works and avoid interference. For example, pricing tests may need to randomise by user to avoid showing different prices to the same person, and marketplace tests may require randomisation by region or time.

**How do you choose metrics for an experiment?** Start from the goal of the change. Choose a primary metric that captures success and is sensitive enough to detect realistic effects, secondary metrics that explain the mechanism, and guardrail metrics that must not deteriorate, such as latency, errors, revenue or user complaints. Define metrics precisely before the test starts.

**How long should an experiment run?** Long enough to reach the planned sample size and to cover natural cycles, typically at least one or two full weeks to capture weekly patterns. Longer tests may be needed for effects that develop slowly or for novelty effects to fade. Avoid stopping as soon as results look significant.

**What is an A/A test, and why run one?** An A/A test compares two identical groups. It checks that the experimentation system works correctly: randomisation is balanced, metrics are computed correctly and the false positive rate matches expectations. Running A/A tests regularly builds trust in the platform.

## Sample Size and Power

**How do you calculate sample size?** Specify the significance level, desired power, baseline metric value or variance, and the minimum detectable effect, the smallest effect worth detecting. Standard formulas or power analysis functions, such as those in statsmodels, then give the required sample size per group. Interviewers often ask you to reason about how sample size changes when inputs change: halving the minimum detectable effect roughly quadruples the required sample size.

**How do you choose the minimum detectable effect?** Based on business relevance and practicality. It should be the smallest effect that would justify the change, considering costs and benefits, and it must be detectable with available traffic in a reasonable time. If the required sample is too large, consider more sensitive metrics, variance reduction or accepting a larger minimum detectable effect.

**What if you do not have enough traffic?** Options include running the test longer, using more sensitive metrics, applying variance reduction techniques, testing bigger changes, or using alternative methods such as quasi-experiments or qualitative research when experiments are not feasible.


## Analysis and Interpretation

**How do you analyse an A/B test?** Check data quality first, including sample ratio mismatch. Then compute the difference in the primary metric between groups, with a confidence interval and p-value from an appropriate test, such as a t-test for means or a test for proportions. Check guardrail and secondary metrics. Look at segments cautiously. Interpret results in the context of practical significance, not only statistical significance.

**What is sample ratio mismatch, and why does it matter?** Sample ratio mismatch occurs when the observed split of units between groups differs significantly from the planned split, for example 52 to 48 instead of 50 to 50 with large samples. It indicates a problem with assignment, logging or filtering, which can bias results. Kohavi, Tang and Xu emphasise checking it as a key trustworthiness test; when it occurs, results should not be trusted until the cause is found.

**What is the difference between statistical and practical significance?** A statistically significant result may be too small to matter for the business, especially with large samples. Conversely, a practically important effect may not reach significance in a small test. Always consider the size of the effect and its confidence interval.

**How do you handle ratio metrics, such as click-through rate per page view, when randomising by user?** Because the analysis unit (page view) differs from the randomisation unit (user), observations within a user are correlated, and naive variance estimates are wrong. Use methods such as the delta method or bootstrapping at the user level to estimate variance correctly.

**What do you do if the test is not significant?** Do not conclude that there is no effect; conclude that the test could not detect an effect of the planned size. Look at the confidence interval to see which effects are plausible. Decide based on context: the change might still be launched for other reasons, iterated or abandoned.

## Pitfalls

**What is peeking, and why is it a problem?** Peeking means checking results repeatedly during a test and stopping when they look significant. Because random fluctuations can cross the significance threshold at some point, this greatly increases the false positive rate. Solutions include fixing the sample size in advance or using sequential testing methods designed for continuous monitoring.

**What is the multiple testing problem?** Testing many metrics, segments or variants increases the chance that some show significant results by chance. Solutions include pre-specifying a primary metric, applying corrections such as Bonferroni or false discovery rate control, and treating exploratory findings as hypotheses for future tests.

**What are novelty and primacy effects?** Novelty effects occur when users react to something new simply because it is new, temporarily inflating engagement. Primacy effects occur when users resist change initially, temporarily depressing metrics. Both fade over time. Running tests longer, analysing effects over time, or focusing on new users can help.

**What is interference, and when does it occur?** Interference occurs when treatment of one unit affects outcomes of another, violating the assumption that units are independent. It is common in marketplaces, social networks and shared resources. Solutions include cluster randomisation, randomising by geography or time, and switchback experiments, which alternate treatment over time periods.

**What is Simpson's paradox, and how might it appear?** A trend that appears in several groups can reverse when groups are combined, due to differences in group composition. In experiments, it can occur when traffic allocation changes during a test or when comparing across segments with different sizes. Consistent allocation and careful analysis avoid it.

**Why should you be careful with segment analysis?** Looking at many segments increases the chance of false positives, and segments defined after treatment can be biased. Pre-specify important segments, correct for multiple comparisons and confirm surprising segment results in follow-up tests.

## Advanced Topics

**What is variance reduction, and how does CUPED work?** Variance reduction techniques make experiments more sensitive, allowing smaller effects to be detected or tests to finish faster. CUPED, short for controlled-experiment using pre-experiment data, adjusts the outcome metric using a covariate measured before the experiment, such as the same metric in a previous period. Because pre-experiment data is unaffected by treatment, the adjustment reduces variance without introducing bias. Regression adjustment more generally achieves similar goals, and tools such as statsmodels support regression-based analysis.

**What is a switchback experiment?** A design in which the whole system alternates between treatment and control over time periods, often used in marketplaces where user-level randomisation would cause interference, such as pricing or dispatch algorithms. Analysis must account for carry-over effects between periods.

**What are long-term holdouts?** A small group of users is kept without a set of changes for a long period, allowing measurement of cumulative and long-term effects, such as retention, that short tests cannot capture.

**How would you test a machine learning model change, such as a new ranking algorithm?** Evaluate offline first using historical data, aware that historical logs reflect the old system. Then run an online A/B test with business and user metrics. Consider interleaving experiments for ranking, which mix results from both algorithms for the same user and can be more sensitive. Monitor guardrails such as latency.

**What is a Bayesian approach to A/B testing?** Bayesian methods estimate the probability distribution of the effect given the data and prior beliefs, allowing statements such as the probability that treatment is better. They can be easier to communicate, but they require choosing priors and do not automatically solve problems such as peeking. Interviewers may ask you to compare frequentist and Bayesian approaches.

## Scenario Questions

Interviewers often present scenarios that combine several topics.

**"The treatment increased conversion by two percent, significant at the five percent level, but revenue per user decreased slightly, not significant. Do you launch?"** A strong answer checks sample ratio mismatch and data quality, looks at the confidence interval for revenue to see whether meaningful losses are plausible, examines whether the conversion gain comes from low-value orders, considers the business priority, and might recommend a longer test focused on revenue or a modified design.

**"Your experiment shows a large positive effect in the first two days, then the effect shrinks. What is happening?"** Likely a novelty effect. Analyse effects by day and by new versus returning users, and base decisions on the stabilised effect.

**"The test group has five percent more users than the control group, although the split should be equal. What do you do?"** This is a sample ratio mismatch. Investigate assignment, logging, bot filtering, redirects or crashes that might affect one group. Do not trust results until resolved.

**"Product wants to test ten variants of a button colour with limited traffic. What do you advise?"** Explain the multiple testing and power problems, suggest prioritising fewer, more meaningful variants, and consider whether the change is likely to matter at all.

## Ethics and Privacy in Experimentation

Experiments affect real users. Interviewers sometimes ask about ethical considerations. Tests that could harm users, such as removing safety features or testing prices that some users might see as unfair, require careful review. Experiments involving vulnerable groups or sensitive domains, such as health or finance, deserve extra care. In Europe, experiments that process personal data must comply with data protection law, including the GDPR. Strong candidates mention review processes, guardrails for user harm and transparency where appropriate.

## How to Prepare

Study the fundamentals until you can explain them clearly in plain language. Work through Kohavi, Tang and Xu's book, focusing on trustworthiness checks, metrics and pitfalls. Review statistics foundations, for example in An Introduction to Statistical Learning, and practise power calculations with Python using statsmodels. Simulate experiments in code: generate data with and without effects, test the impact of peeking, multiple testing and variance reduction. Simulations build intuition and give you concrete examples for interviews.

Practise scenario questions aloud. Read about experimentation practices at companies that publish engineering and data science blogs, and articles in Harvard Business Review on the business value of experimentation. If you work in a product team, review past experiments and the decisions made.

## Common Mistakes in Interviews

- Misinterpreting p-values or confidence intervals.
- Proposing to stop a test as soon as it is significant.
- Ignoring sample ratio mismatch and data quality checks.
- Choosing metrics without connecting them to the goal.
- Ignoring interference in marketplaces and social products.
- Treating non-significant results as proof of no effect.
- Making decisions mechanically from significance without considering effect size, trade-offs and strategy.

## Explaining Results to Non-Technical Stakeholders

Interviewers often ask how you would communicate results. A good approach translates statistics into business language: "The new checkout increased conversion by about two percent; the plausible range is from roughly one to three percent. At our traffic, that is meaningful additional revenue. We saw no harm to page speed or returns." Avoid jargon such as p-values in executive summaries, but be ready to explain them when asked. Show uncertainty as ranges rather than single numbers, and be clear about what the test did and did not measure, such as long-term effects.

## Building an Experimentation Culture

For senior roles, interviewers may ask how you would improve experimentation in an organisation. Strong answers cover a reliable platform with automated trustworthiness checks, clear guidelines for metrics and analysis, review of experiment designs before launch, education for product managers and engineers, a repository of past experiments to share learning, and leadership support for decisions based on evidence. Explain that a healthy culture treats failed experiments as learning and values rigour over speed when stakes are high.

## When Not to Run an A/B Test

Strong candidates also know when an experiment is not the right tool. If traffic is too low to detect meaningful effects, if a change is legally required or clearly beneficial, if randomisation would be unethical, or if the decision is easily reversible and cheap, other approaches may be better: staged rollouts with monitoring, quasi-experimental analysis, user research or simply making the change and measuring carefully. Showing this judgement signals that you see experiments as a means to better decisions, not as a ritual.

## Key Takeaways

- A/B testing interview questions cover fundamentals, design, sample size and power, analysis, pitfalls, advanced topics and scenario judgement.
- Explain p-values, confidence intervals and power precisely, avoiding common misinterpretations.
- Always check trustworthiness, especially sample ratio mismatch, before interpreting results.
- Know the classic pitfalls: peeking, multiple testing, novelty effects, interference and careless segment analysis.
- Make decisions using effect sizes, uncertainty, guardrails and strategy, and communicate them in business language.

## Where to Start

Simulate an A/B test in Python this week, compute power for different effect sizes with statsmodels, and test what happens to false positives when you peek at results daily.

When you are ready, browse product data science and experimentation roles across the Netherlands, filtered by city and distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: candidate preparing for a product data science interview) Which A/B testing topics are asked most often?
P-values and confidence intervals, sample size and power, choosing metrics and randomisation units, interpreting mixed results, and pitfalls such as peeking, multiple testing, sample ratio mismatch and novelty effects.

### (Scenario: candidate explaining a p-value) What is the most common mistake when explaining p-values?
Saying it is the probability that the null hypothesis is true or that the result is due to chance. It is the probability of data at least as extreme as observed if there were no effect.

### (Scenario: candidate facing a peeking question) Why is stopping an experiment early a problem?
Checking results repeatedly and stopping when significant inflates the false positive rate. Use a fixed sample size, or sequential testing methods designed for continuous monitoring.

### (Scenario: candidate asked about marketplaces) How do network effects affect A/B tests?
Treated and control users can influence each other, for example by competing for the same supply, which biases results. Cluster, regional or time-based randomisation and switchback designs can reduce this interference.

### (Scenario: candidate asked about mixed results) What should I do if the primary metric improves but a guardrail worsens?
Check statistical reliability and segments, weigh the trade-off against strategy and long-term effects, look for ways to modify the change, and make a reasoned recommendation rather than a mechanical decision.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Which A/B testing topics are asked most often?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "P-values and confidence intervals, sample size and power, choosing metrics and randomisation units, interpreting mixed results, and pitfalls such as peeking, multiple testing, sample ratio mismatch and novelty effects."
      }
    },
    {
      "@type": "Question",
      "name": "What is the most common mistake when explaining p-values?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Saying it is the probability that the null hypothesis is true or that the result is due to chance. It is the probability of data at least as extreme as observed if there were no effect."
      }
    },
    {
      "@type": "Question",
      "name": "Why is stopping an experiment early a problem?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Checking results repeatedly and stopping when significant inflates the false positive rate. Use a fixed sample size, or sequential testing methods designed for continuous monitoring."
      }
    },
    {
      "@type": "Question",
      "name": "How do network effects affect A/B tests?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Treated and control users can influence each other, for example by competing for the same supply, which biases results. Cluster, regional or time-based randomisation and switchback designs can reduce this interference."
      }
    },
    {
      "@type": "Question",
      "name": "What should I do if the primary metric improves but a guardrail worsens?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Check statistical reliability and segments, weigh the trade-off against strategy and long-term effects, look for ways to modify the change, and make a reasoned recommendation rather than a mechanical decision."
      }
    }
  ]
}
</script>
