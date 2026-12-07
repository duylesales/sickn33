---
Title: "Machine Learning Interview Questions: The Fundamentals European Employers Test and How to Answer Them"
Keywords: machine learning interview questions, ml interview questions, machine learning fundamentals interview, data scientist interview prep, ml engineer interview, OnlyAIJobs
Buyer Stage: Decision
Target Persona: A (Student or recent graduate)
Content Format: Interview Guide
---

# Machine Learning Interview Questions: The Fundamentals European Employers Test and How to Answer Them

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Machine Learning Interview Questions: The Fundamentals European Employers Test and How to Answer Them",
  "description": "An interview guide to machine learning interview questions for graduates and early-career candidates: bias and variance, overfitting, validation, metrics, feature engineering, common algorithms, deep learning basics, data leakage, imbalanced data, LLM questions and how to structure strong answers.",
  "author": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "publisher": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "datePublished": "2028-01-30",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://onlyaijobs.eu/blog/machine-learning-interview-questions"},
  "inLanguage": "en",
  "citation": [
    {"@type": "CreativeWork", "name": "Google for Developers: Machine Learning Crash Course", "url": "https://developers.google.com/machine-learning/crash-course"},
    {"@type": "CreativeWork", "name": "Google for Developers: Machine Learning Glossary", "url": "https://developers.google.com/machine-learning/glossary"},
    {"@type": "CreativeWork", "name": "scikit-learn: Model selection and evaluation", "url": "https://scikit-learn.org/stable/model_selection.html"},
    {"@type": "CreativeWork", "name": "scikit-learn: Cross-validation", "url": "https://scikit-learn.org/stable/modules/cross_validation.html"},
    {"@type": "CreativeWork", "name": "An Introduction to Statistical Learning", "url": "https://www.statlearning.com/"},
    {"@type": "CreativeWork", "name": "Goodfellow, Bengio and Courville: Deep Learning", "url": "https://www.deeplearningbook.org/"},
    {"@type": "CreativeWork", "name": "Dive into Deep Learning", "url": "https://d2l.ai/"},
    {"@type": "CreativeWork", "name": "Mathematics for Machine Learning", "url": "https://mml-book.github.io/"},
    {"@type": "CreativeWork", "name": "Stanford CS229: Machine Learning", "url": "https://cs229.stanford.edu/"},
    {"@type": "CreativeWork", "name": "PyTorch documentation", "url": "https://pytorch.org/docs/stable/index.html"},
    {"@type": "CreativeWork", "name": "Regulation (EU) 2024/1689 (AI Act) on EUR-Lex", "url": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"}
  ],
  "mentions": [
    {"@type": "Organization", "name": "OnlyAIJobs"},
    {"@type": "Thing", "name": "Machine learning"},
    {"@type": "Thing", "name": "Model evaluation"},
    {"@type": "Thing", "name": "Overfitting"},
    {"@type": "Thing", "name": "Cross-validation"},
    {"@type": "Thing", "name": "Technical interviews"}
  ]
}
</script>

Every machine learning interview, whatever the job title, eventually reaches the same moment. The interviewer leans back and asks something that sounds simple: "What is overfitting?" or "How would you evaluate this model?" or "Why might your validation score be much better than production performance?" These questions are not trick questions. They are the fastest way for an experienced practitioner to find out whether a candidate understands machine learning or has only used it.

For graduates and early-career candidates, the fundamentals round can feel like a final exam with no syllabus. In reality, the syllabus is fairly stable. Across European employers, from scale-ups to banks, manufacturers and public research organisations, machine learning interview questions return to a recognisable set of topics: generalisation, validation, metrics, features, common algorithms, deep learning basics, data problems and, increasingly, large language models. This guide walks through those topics with representative questions and explains what a strong answer contains.

It complements our separate guides on coding interviews for data scientists, ML system design interviews and behavioural interview questions. Here, the focus is on conceptual understanding. The questions below are illustrative, written to reflect common patterns, not copied from any employer's interview.

## How the Fundamentals Round Works

The fundamentals round can take several forms:

- **A conversational round** where the interviewer asks a sequence of conceptual questions, often building on your previous answer.
- **A case-based round** where you discuss how to approach a modelling problem, and conceptual questions arise naturally.
- **A project deep dive** where the interviewer probes decisions you made in a past project or thesis.
- **A written or online quiz**, sometimes used as a screen for graduate programmes.

In every format, interviewers follow up. If you say "I used cross-validation", the next question will be "Which kind, and why?" If you say "I used F1", the next question will be "Why not accuracy, and what threshold did you choose?" The best preparation is not memorising definitions but being able to explain reasoning two or three levels deep.

## Theme 1: Generalisation, Bias and Variance

**Representative questions:**

- "What is overfitting, and how do you detect it?"
- "Explain the bias-variance trade-off."
- "How does regularisation help?"
- "Your training accuracy is 99 percent and validation accuracy is 70 percent. What do you do?"

**What strong answers contain.** Overfitting happens when a model learns patterns specific to the training data, including noise, that do not generalise to new data. You detect it by comparing performance on training and held-out data. The bias-variance trade-off describes how simpler models may systematically miss patterns (high bias) while flexible models may be sensitive to the particular training sample (high variance). *An Introduction to Statistical Learning*, freely available online, explains this trade-off clearly and is one of the best preparation resources for this theme.

Regularisation constrains the model, for example by penalising large weights (L1 or L2), limiting tree depth, using dropout in neural networks or stopping training early. Strong candidates mention that L1 regularisation tends to produce sparse coefficients, which can act as feature selection, while L2 shrinks coefficients smoothly.

For the 99 versus 70 percent scenario, good answers list options in a sensible order: check for data problems or leakage differences between sets, simplify the model or add regularisation, collect more data, improve features, and use cross-validation to get a more reliable estimate. Strong candidates also ask whether training and validation data come from the same distribution, because a large gap can indicate distribution shift rather than overfitting.

## Theme 2: Validation and Data Splitting

**Representative questions:**

- "Why do we need a separate test set if we already have a validation set?"
- "Explain k-fold cross-validation. When is it inappropriate?"
- "How would you split data for a time series problem?"
- "How do you split data when multiple rows belong to the same customer?"

**What strong answers contain.** The validation set guides model selection and tuning; the test set provides a final, unbiased estimate after all decisions are made. If you tune on the test set, it stops being a fair estimate.

k-fold cross-validation splits data into k folds, trains on k-1 and validates on the remaining fold, rotating through all folds. The scikit-learn documentation on cross-validation describes several variants, including stratified folds that preserve class proportions, group-based folds that keep related samples together and time series splits that respect temporal order. Strong candidates explain when each applies: stratified for imbalanced classification, group-based when rows from the same customer, patient or device must not appear in both training and validation, and time-based splits when the model will predict the future from the past.

Explaining why random splits fail for time series, because they let the model learn from the future, is a classic test of understanding.

## Theme 3: Metrics

**Representative questions:**

- "When is accuracy a bad metric?"
- "Explain precision and recall. Which matters more for fraud detection? For cancer screening?"
- "What does ROC AUC measure? When would you prefer precision-recall AUC?"
- "How do you choose a classification threshold?"
- "Which regression metric would you use and why?"

**What strong answers contain.** Accuracy misleads under class imbalance: predicting "no fraud" for every transaction can score very high accuracy while catching nothing. Precision is the share of positive predictions that are correct; recall is the share of actual positives that are found. The right balance depends on costs: missed cancer cases are severe, so screening often prioritises recall, while fraud teams must balance missed fraud against the capacity to investigate false alarms. Google's Machine Learning Crash Course has clear modules on classification metrics, thresholds and ROC curves.

ROC AUC measures how well a model ranks positives above negatives across thresholds. Under strong imbalance, precision-recall curves often give a more informative picture because they focus on the positive class.

Thresholds should reflect business costs and capacity, not a default of 0.5. Strong candidates mention calibration: if predicted probabilities are used directly, for example in pricing or risk, they should match observed frequencies.

For regression, good answers compare mean absolute error, which is robust to outliers and easy to interpret, with root mean squared error, which penalises large errors more heavily, and mention percentage errors and their pitfalls when actual values are near zero.

## Theme 4: Features and Data Preparation

**Representative questions:**

- "How do you handle missing values?"
- "How would you encode a categorical feature with thousands of levels?"
- "Why scale features, and for which models does it matter?"
- "What is data leakage? Give an example."

**What strong answers contain.** Missing value strategies depend on why data is missing. Options include dropping rows or features, imputing with simple statistics or models, and adding indicator features that mark missingness, since missingness itself can be informative.

For high-cardinality categories, good answers mention target encoding with careful cross-fitting to avoid leakage, hashing, grouping rare categories and learned embeddings. One-hot encoding thousands of levels can be inefficient and sparse.

Scaling matters for distance-based models and gradient-based optimisation, such as k-nearest neighbours, support vector machines, regularised linear models and neural networks, and generally much less for tree-based models.

Data leakage is when information that would not be available at prediction time enters training. Classic examples include features computed after the outcome, scaling or encoding fitted on the full dataset before splitting, and duplicate records across training and test sets. Strong candidates explain how pipelines, such as those in scikit-learn, help ensure preprocessing is fitted only on training folds.

## Theme 5: Classic Algorithms

**Representative questions:**

- "Explain how a decision tree chooses splits."
- "What is the difference between bagging and boosting?"
- "Why does a random forest usually outperform a single tree?"
- "How does logistic regression work, and how do you interpret its coefficients?"
- "When would you choose a linear model over gradient boosting?"

**What strong answers contain.** Decision trees choose splits that most reduce impurity, measured for example by Gini impurity or entropy for classification and variance for regression. Bagging trains models on bootstrap samples and averages them, reducing variance; random forests add random feature selection at each split to decorrelate trees. Boosting trains models sequentially, each focusing on the errors of the previous ones, reducing bias. Gradient boosting libraries are a common default for tabular data in industry.

Logistic regression models the log-odds of the positive class as a linear function of features. Coefficients represent changes in log-odds per unit change in a feature, holding others constant, which makes the model interpretable when features are well understood.

Strong candidates explain that linear models can be preferable when interpretability, regulatory transparency, small datasets or stable behaviour matter, and that a simple baseline should be built before complex models. Stanford's CS229 materials and *An Introduction to Statistical Learning* cover these algorithms at different levels of mathematical depth.

## Theme 6: Deep Learning Basics

**Representative questions:**

- "Explain backpropagation in simple terms."
- "What are vanishing gradients and how are they addressed?"
- "What does batch normalisation do?"
- "Why do transformers use attention?"
- "How would you choose a learning rate?"

**What strong answers contain.** Backpropagation applies the chain rule to compute how the loss changes with respect to each parameter, enabling gradient-based optimisation. Vanishing gradients occur when gradients shrink through many layers, slowing learning in early layers; remedies include suitable activation functions such as ReLU, careful initialisation, normalisation layers and residual connections.

Batch normalisation normalises layer inputs within a batch, which tends to stabilise and speed up training. Attention lets a model weigh different positions in a sequence when computing representations, enabling transformers to capture long-range dependencies and to parallelise training better than recurrent networks.

For learning rates, good answers mention starting from known defaults for the optimiser, using learning rate schedules or warm-up, monitoring training curves and running small sweeps. *Deep Learning* by Goodfellow, Bengio and Courville and the open textbook *Dive into Deep Learning* are standard references; the latter pairs explanations with runnable code, and the PyTorch documentation is useful for implementation details.

## Theme 7: Imbalanced and Messy Data

**Representative questions:**

- "Only 0.5 percent of your labels are positive. What do you do?"
- "Your labels are noisy. How does that affect training and evaluation?"
- "How do you detect distribution shift between training and production?"

**What strong answers contain.** For imbalance: use appropriate metrics, consider class weights, resampling or focal losses, tune thresholds and, above all, ensure the evaluation reflects the real-world base rate. Strong candidates caution that oversampling before splitting causes leakage.

For noisy labels: estimate noise through relabelling samples, use robust losses or models, and be aware that noisy test labels cap measurable performance.

For distribution shift: compare feature distributions between training and recent data, monitor prediction distributions, and train a classifier to distinguish old from new data; if it succeeds easily, the distributions differ.

## Theme 8: Large Language Model Questions

Even for roles that are not LLM-focused, interviewers increasingly ask a few questions about language models.

**Representative questions:**

- "What is the difference between fine-tuning and retrieval-augmented generation?"
- "Why do LLMs hallucinate?"
- "How would you evaluate an LLM-based feature?"
- "What is tokenisation and why does it matter?"

**What strong answers contain.** Fine-tuning changes model weights using task-specific data; retrieval-augmented generation supplies relevant documents at inference time without changing weights, which helps with up-to-date or private knowledge. LLMs generate plausible continuations based on learned patterns rather than verified facts, so they can produce fluent but incorrect statements, especially when the needed knowledge is missing or the prompt is ambiguous. Evaluation should combine task-specific test sets, human review, automated checks and monitoring after deployment. Tokenisation splits text into units the model processes; it affects cost, context limits and performance across languages, which matters in multilingual Europe.

## Theme 9: Responsible ML and Regulation

**Representative questions:**

- "How would you check a model for unfair outcomes?"
- "How would you explain a model's prediction to a non-technical stakeholder?"
- "Does the EU AI Act affect the systems you might build here?"

**What strong answers contain.** Fairness checks compare performance and outcomes across relevant groups, with awareness that different fairness definitions can conflict. Explanations can use global feature importance, local explanation methods or inherently interpretable models, always with caveats. On the EU AI Act, candidates are not expected to be lawyers, but strong answers show awareness that obligations depend on the use case's risk classification and that high-risk systems, for example in employment, credit scoring and certain public services, face requirements around data governance, documentation, human oversight, accuracy and robustness.

## How to Structure a Strong Answer

A reliable structure for conceptual questions has four parts:

1. **Define** the concept briefly and correctly.
2. **Explain why it matters** in practice.
3. **Give an example**, ideally from your own project.
4. **Mention trade-offs or limitations.**

For example, asked about cross-validation: define it in one sentence, explain that it gives a more stable estimate than a single split, mention that you used group k-fold in your thesis because patients had multiple records, and note that it is computationally expensive and inappropriate for time series without modification. That answer takes under a minute and shows depth.

## A Four-Week Preparation Plan

**Week 1: core concepts.** Work through the relevant chapters of *An Introduction to Statistical Learning* and Google's Machine Learning Crash Course. Write one-paragraph explanations of each concept in your own words.

**Week 2: evaluation.** Practise metrics, thresholds and validation strategies with scikit-learn on a public dataset. Deliberately introduce leakage and see how it inflates scores.

**Week 3: deep learning and LLMs.** Review backpropagation, optimisation, regularisation and attention with *Dive into Deep Learning*. Build a small model in PyTorch. Read about retrieval-augmented generation and evaluation.

**Week 4: mock interviews.** Ask a friend to quiz you with follow-up questions. Record yourself explaining your thesis or main project, then check where your explanations become vague.

If your mathematics feels rusty, *Mathematics for Machine Learning* covers linear algebra, calculus and probability with a machine learning focus.

## Questions You Can Ask the Interviewer

Ending well matters. Thoughtful questions include: "Which models are in production today, and how are they monitored?", "How do data scientists and engineers split responsibilities here?", "What does a typical first project look like for someone in this role?" and "How do you decide when a simple model is good enough?" These questions show you think about machine learning as a practice, not just a set of algorithms.

## What the Learning Resources Show

**Google's Machine Learning Crash Course and Glossary** provide accessible explanations of core concepts and metrics.

**scikit-learn's model selection documentation** describes validation strategies including stratified, group and time series splits.

***An Introduction to Statistical Learning*** explains bias, variance, regularisation and classic algorithms.

**Goodfellow, Bengio and Courville's *Deep Learning*** and ***Dive into Deep Learning*** cover neural network fundamentals.

***Mathematics for Machine Learning*** and **Stanford CS229** provide mathematical depth.

**The EU AI Act** frames responsible ML questions in Europe.

## Common Mistakes

**Reciting definitions without examples.** Interviewers want to see understanding, not memory.

**Ignoring data problems.** Leakage, shift and label quality explain many real-world failures.

**Defaulting to complex models.** Always mention a baseline.

**Saying "accuracy" for imbalanced problems.** It signals inexperience immediately.

**Bluffing.** Saying "I am not sure, but here is how I would reason about it" is far better than inventing an answer.

## Key Takeaways

- Machine learning interview questions focus on generalisation, validation, metrics, features, algorithms, deep learning, data problems and LLM basics.
- Strong answers define, explain relevance, give an example and mention trade-offs.
- Validation strategy and metric choice are where interviewers most often separate candidates.
- Free resources such as *An Introduction to Statistical Learning*, Google's Crash Course and *Dive into Deep Learning* cover nearly everything you need.
- Practise explaining concepts aloud, with follow-up questions.

## Where to Start

Write one-paragraph explanations of twenty core concepts this week, then practise them aloud with a friend who asks "why?" after every answer. When you are ready, explore graduate and junior machine learning vacancies at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs). Employers hiring machine learning talent can list their first vacancy free via info@onlyaijobs.eu.

## Frequently Asked Questions

### (Scenario: master's graduate) Do I need to derive algorithms mathematically in interviews?
Sometimes for research roles, rarely for applied roles. You should understand the intuition and key equations.

### (Scenario: candidate with one big thesis project) Will interviewers ask about my thesis?
Very likely. Be ready to justify every modelling and evaluation decision.

### (Scenario: bootcamp graduate) Which topic should I strengthen first?
Validation and metrics, because they reveal understanding most quickly.

### (Scenario: candidate for a non-LLM role) Will I still get LLM questions?
Often a few. Know the basics of fine-tuning, retrieval and hallucination.

### (Scenario: employer) Can we list machine learning roles on OnlyAIJobs?
Yes. Your first vacancy is free via info@onlyaijobs.eu.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Do I need to derive algorithms mathematically in ML interviews?", "acceptedAnswer": {"@type": "Answer", "text": "Sometimes for research roles, rarely for applied roles; understand intuition and key equations."}},
    {"@type": "Question", "name": "Will interviewers ask about my thesis?", "acceptedAnswer": {"@type": "Answer", "text": "Very likely; be ready to justify modelling and evaluation decisions."}},
    {"@type": "Question", "name": "Which ML interview topic should I strengthen first?", "acceptedAnswer": {"@type": "Answer", "text": "Validation and metrics."}},
    {"@type": "Question", "name": "Will I get LLM questions for a non-LLM role?", "acceptedAnswer": {"@type": "Answer", "text": "Often a few; know fine-tuning, retrieval and hallucination basics."}},
    {"@type": "Question", "name": "Can we list machine learning roles on OnlyAIJobs?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; the first vacancy is free via info@onlyaijobs.eu."}}
  ]
}
</script>
