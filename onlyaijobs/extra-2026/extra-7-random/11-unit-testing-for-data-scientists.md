---
Title: "Unit Testing for Data Scientists: A Practical Guide for Your First Data Job"
Keywords: unit testing for data scientists, pytest for data science, testing data pipelines, data science code quality, junior data scientist skills
Buyer Stage: Consideration
Target Persona: A (Student or recent graduate)
Content Format: Skills Guide
---

# Unit Testing for Data Scientists: A Practical Guide for Your First Data Job

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Unit Testing for Data Scientists: A Practical Guide for Your First Data Job",
  "description": "A beginner-friendly guide to unit testing for data scientists: why employers care, what to test in data and ML code, how to use pytest, fixtures and property-based testing, testing data transformations and models, and how to show testing skills in applications.",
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
  "datePublished": "2028-03-20",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/unit-testing-for-data-scientists"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Unit testing"
    },
    {
      "@type": "Thing",
      "name": "Data science"
    },
    {
      "@type": "Thing",
      "name": "Software quality"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "pytest documentation",
      "url": "https://docs.pytest.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "Hypothesis documentation",
      "url": "https://hypothesis.readthedocs.io/"
    },
    {
      "@type": "CreativeWork",
      "name": "pandas documentation",
      "url": "https://pandas.pydata.org/docs/"
    },
    {
      "@type": "CreativeWork",
      "name": "Great Expectations",
      "url": "https://greatexpectations.io/"
    },
    {
      "@type": "CreativeWork",
      "name": "Software Carpentry",
      "url": "https://software-carpentry.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "The Turing Way",
      "url": "https://book.the-turing-way.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "Google: Rules of Machine Learning",
      "url": "https://developers.google.com/machine-learning/guides/rules-of-ml"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "pytest"
    },
    {
      "@type": "Thing",
      "name": "Hypothesis"
    },
    {
      "@type": "Thing",
      "name": "pandas"
    },
    {
      "@type": "Thing",
      "name": "Great Expectations"
    },
    {
      "@type": "Thing",
      "name": "Continuous integration"
    },
    {
      "@type": "Organization",
      "name": "Software Carpentry"
    }
  ]
}
</script>

Most data science courses teach statistics, machine learning and visualisation. Far fewer teach testing. As a result, many graduates arrive in their first data job able to train a model but unsure how to show that their code works correctly. In a team, that gap becomes visible quickly. A colleague changes a function, a report changes silently, and nobody knows whether the old or the new number is right.

Employers increasingly expect data scientists to write tested code, especially in teams where models and analyses feed production systems or important decisions. Job descriptions mention "writing production-quality code", "software engineering best practices" or simply "unit tests". For graduates, testing is one of the fastest ways to look more professional than other candidates.

This guide explains unit testing for data scientists from the ground up: why it matters, what to test, how to write tests with pytest, how to test data transformations and models, and how to show these skills in applications and interviews.

## Why Testing Matters in Data Science

In software engineering, tests protect code from regressions: changes that accidentally break existing behaviour. In data science, the stakes can be higher, because errors are often silent. A bug in a web application usually produces an error message. A bug in a feature calculation produces a plausible-looking number that is wrong.

Consider a few examples:

- A function that calculates customer tenure counts days instead of months after someone changes a date library.
- A data cleaning step drops rows with missing values in a column that later became optional, removing a fifth of the data.
- A preprocessing function sorts data differently from before, misaligning labels and features.

Each of these could produce a model or report that looks fine but is wrong. Tests catch such problems early, when they are cheap to fix.

Testing also makes refactoring safe. When you want to speed up a slow function or restructure code, tests confirm that behaviour stays the same. And tests serve as documentation: a test that shows "this function returns 3 for this input" explains what the function is supposed to do.

Educational initiatives such as Software Carpentry and community handbooks such as The Turing Way include testing among the core skills for anyone writing research or analytical code, for exactly these reasons.

## What Is a Unit Test?

A unit test checks a small piece of code, usually a single function, in isolation. You give the function a known input and check that the output matches what you expect.

For example, if you have a function that converts a column of Dutch postcodes to their numeric part, a unit test might pass a small list of postcodes and check that the result contains the expected four-digit numbers. Another test might check what happens with a postcode containing a space, a lowercase letter or a missing value.

Unit tests should be fast, independent of each other and deterministic, meaning they give the same result every time. They complement other kinds of testing, such as integration tests that check how components work together and data quality tests that check real datasets.

## Getting Started With pytest

pytest is the most widely used testing framework in the Python data ecosystem, and its documentation is beginner-friendly. The basics are simple:

1. Put your functions in a Python module rather than only in a notebook.
2. Create a file whose name starts with `test_`.
3. Write functions whose names start with `test_` and use `assert` statements to check results.
4. Run `pytest` from the command line.

pytest finds and runs your tests and reports which passed and which failed, with clear messages showing the difference between expected and actual values.

Several pytest features are especially useful for data scientists:

- **Fixtures** provide reusable test data, such as a small DataFrame used by many tests.
- **Parametrisation** runs the same test with many inputs, which is ideal for edge cases.
- **Approximate comparisons** help with floating-point results, where exact equality is fragile.
- **Markers** let you separate fast unit tests from slower tests.

## Moving Code Out of Notebooks

Testing starts with structure. Code that lives only in notebook cells is hard to test, because it is not organised into functions and depends on variables defined earlier in the notebook.

A practical habit is to explore in notebooks, then move reusable logic into functions in a Python package within your project. Notebooks import those functions. Tests import the same functions. This structure makes code easier to test, reuse and review.

Functions that are easy to test usually share some characteristics: they take inputs as arguments rather than reading global variables, return outputs rather than modifying data in place, and do one clear thing. Writing functions this way improves your code even before you write a single test.

## What to Test in Data Science Code

Not everything needs a test. Focus on code where errors would be costly or hard to notice.

**Data transformations.** Cleaning functions, feature calculations, joins and aggregations are the most valuable targets. Test them with small, hand-crafted DataFrames where you know the correct answer.

**Business logic.** Rules such as "customers are active if they purchased in the last 90 days" should be tested, including boundary cases like exactly 90 days.

**Edge cases.** Empty inputs, missing values, duplicates, unexpected categories, extreme values and different date formats. Many real-world bugs live here.

**Parsing and validation.** Functions that read files, parse dates or validate inputs.

**Metric calculations.** Custom evaluation metrics and business KPIs, where a small mistake can change conclusions.

**Model wrapper code.** Preprocessing and postprocessing around models, and the interface that produces predictions from raw inputs.

## Testing pandas Code

Much data science code manipulates pandas DataFrames, and the pandas documentation includes testing utilities that compare DataFrames and Series while handling details such as column order, index and data types. Using these utilities is more reliable than comparing values manually.

Good practices for testing pandas code include:

- Build small input DataFrames directly in the test, with only the columns needed.
- Define the expected output explicitly, so a reader can see what the function should do.
- Test data types as well as values; a column that silently becomes an object type can cause problems later.
- Test missing value handling explicitly.
- Keep test data small enough to reason about by hand.

For example, to test a function that computes each customer's total spending, create a DataFrame with three customers and a handful of transactions, including one customer with no transactions and one transaction with a missing amount, and check the output against your expectations.

## Property-Based Testing

Hand-written examples test the cases you think of. Property-based testing tests cases you might not think of. With a library such as Hypothesis, you describe properties that should always hold, and the library generates many random inputs to try to break them.

Examples of properties in data science:

- A normalisation function always returns values between 0 and 1.
- A deduplication function never returns more rows than it received.
- Splitting data into train and test sets never puts the same identifier in both.
- A function that converts currencies and back returns approximately the original amount.

The Hypothesis documentation explains how to write these tests and how the library shrinks failing inputs to minimal examples, which makes debugging easier. Property-based tests are particularly good at finding edge cases involving empty inputs, unusual characters or extreme values.

## Testing Machine Learning Code

Testing models is different from testing deterministic functions, because model outputs depend on data and randomness. Still, several useful tests are possible.

**Shape and type tests.** The model returns one prediction per input row, with the expected type and range.

**Determinism tests.** With fixed seeds, training on the same data produces the same results.

**Small-data overfitting tests.** A model should be able to fit a tiny dataset almost perfectly. If it cannot, something is wrong with the training code.

**Invariance tests.** Changing irrelevant features should not change predictions much. For example, changing a customer's name should not change their credit score.

**Directional tests.** Changing a feature in a known direction should change the prediction in the expected direction. Higher income, all else equal, might be expected to increase a credit limit prediction.

**Consistency tests.** Predictions from the packaged model match predictions from the training environment for a fixed set of inputs.

Google's Rules of Machine Learning include practical advice about testing infrastructure separately from the model and checking for consistency between training and serving, which these tests support.

## Unit Tests Versus Data Quality Tests

Unit tests check code with controlled inputs. Data quality tests check real data as it flows through pipelines. Both are needed.

A unit test confirms that your deduplication function works on a small example. A data quality test confirms that today's real customer table has no duplicate identifiers. Tools such as Great Expectations express data quality expectations, such as uniqueness, null rates and value ranges, and run them on real datasets.

Graduates who understand this distinction and can describe both kinds of testing impress interviewers, because it shows awareness of how data systems fail in practice.

## Running Tests Automatically

Tests are most valuable when they run automatically. In professional teams, tests run in a continuous integration pipeline every time someone pushes code or opens a pull request. If a test fails, the change is not merged until it is fixed.

For personal projects, you can set up a simple CI workflow on a code hosting platform that runs pytest on every push. A green test badge in a portfolio repository is a small but visible signal that you work professionally.

## How Much Testing Is Enough?

Beginners sometimes worry about coverage targets. In data science, it is more useful to focus on risk than on percentages. Test the functions whose failure would be costly or hard to detect, and test edge cases you have encountered in real data. Add a test every time you fix a bug, so the same bug cannot return.

Over time, this approach builds a meaningful test suite without slowing down exploration. Tests for one-off exploratory analysis are rarely worth it; tests for code that will be reused, scheduled or deployed almost always are.

## Common Mistakes

- **Testing only the happy path.** Real data is messy; test missing values, duplicates and odd formats.
- **Using large real datasets in unit tests.** They make tests slow and hard to understand. Use small, synthetic examples.
- **Tests that depend on each other.** Each test should set up its own data.
- **Comparing floats exactly.** Use approximate comparisons.
- **Testing implementation details.** Test what a function does, not how it does it, so tests survive refactoring.
- **Ignoring failing tests.** A test suite that is always partly red loses its value.

## A Worked Example: Testing a Feature Function

Suppose you write a function that calculates, for each customer, the number of orders in the 30 days before a reference date. What tests would you write?

First, a basic case: a customer with three orders, two inside the window and one outside, should get a count of two. Second, boundary cases: an order exactly 30 days before the reference date and one on the reference date itself, to check whether the window is inclusive or exclusive, and to make that decision explicit. Third, a customer with no orders should get zero rather than disappearing from the output. Fourth, orders with missing dates should be handled according to a clear rule. Fifth, a property-based test could check that the count is never negative and never exceeds the total number of orders for that customer.

Writing these tests forces you to decide how the function should behave in each case, which is often where hidden assumptions surface. In interviews, walking through this kind of reasoning shows careful thinking.

## How Employers Assess Testing Skills

**Take-home assignments.** Including a few meaningful tests in a take-home submission is one of the simplest ways to stand out. Reviewers notice.

**Portfolio reviews.** A GitHub project with a test folder, a CI workflow and clear structure signals professional habits.

**Interview questions.** How do you make sure your code is correct? How would you test this function? What would you do if a colleague's change broke a report?

**Pair programming.** Some interviews involve writing or extending tests for a small function together with an interviewer.

## Resources for Learning

The pytest documentation covers basics, fixtures and parametrisation with clear examples.

The Hypothesis documentation explains property-based testing and includes examples relevant to data processing.

The pandas documentation describes testing utilities for comparing DataFrames and Series.

The Great Expectations documentation explains data quality testing on real datasets.

Software Carpentry offers lessons on testing and good programming practice for researchers and analysts.

The Turing Way includes chapters on code testing and reproducible research practices.

Google's Rules of Machine Learning provide practical advice on testing ML systems.

## Test-Driven Habits Without Dogma

Some software engineers practise test-driven development, writing a failing test before writing the code that makes it pass. Data scientists do not need to adopt this strictly, but borrowing the idea occasionally helps. When you are about to write a tricky feature calculation, writing two or three test cases first forces you to define what correct output looks like. That clarity often prevents bugs entirely.

Another useful habit is writing a test whenever you find a bug. Reproduce the bug in a test, watch it fail, fix the code and watch it pass. Over time, your test suite becomes a record of every mistake your project has already made, and it ensures none of them comes back.

## Testing in Collaborative Teams

In a team, tests become a shared safety net. When a colleague changes a shared function, your tests tell them immediately if they broke something you depend on. Code review becomes easier, because reviewers can see from the tests what behaviour is expected. New team members learn how the code works by reading tests.

As a graduate joining a team, look at how existing tests are organised and follow the same conventions. If a project has few tests, adding tests to the code you touch is a welcome contribution that builds trust with senior colleagues. Many experienced data scientists remember the junior colleague who quietly made a fragile pipeline safer by adding tests; it is a reputation worth having.

## Testing SQL and Pipeline Code

Not all data science code is Python. A lot of logic lives in SQL queries, transformation frameworks and pipeline configuration. These can be tested too. Transformation frameworks often support tests for uniqueness, non-null values and accepted values, and some allow unit tests with fixed input rows. SQL queries can be tested by running them against small test tables in a local database and comparing results with expected outputs.

If your future team works mainly in SQL, mentioning that you know how to test SQL logic, not only Python, shows that you understand testing as a principle rather than a tool.

## Key Takeaways

- Unit testing for data scientists protects against silent errors in transformations, business logic and model code.
- Move reusable logic from notebooks into functions so it can be tested.
- Use pytest with small, hand-crafted DataFrames, fixtures and parametrised edge cases.
- Add property-based tests, model sanity tests and data quality tests for broader protection.
- Tests in take-home tasks and portfolio projects are a simple, visible way to stand out as a graduate.

## Where to Start

Pick one of your projects, move its key functions into a module, write tests for three of them including edge cases, and set up automatic test runs on every push.

When you are ready to apply, browse junior and graduate data science roles across the Netherlands, filtered by city and distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: graduate with notebook projects) Do data scientists really need to write unit tests?
In teams where code is reused, scheduled or deployed, yes. Tests catch silent errors and make changes safe. For one-off exploration, they are less important.

### (Scenario: student starting out) What should I test first?
Start with data transformations and feature calculations, especially edge cases such as missing values, duplicates and boundary dates.

### (Scenario: junior data scientist) How do I test machine learning models?
Test shapes and types, determinism with fixed seeds, the ability to overfit tiny data, invariance and directional expectations, and consistency between training and serving.

### (Scenario: candidate doing a take-home task) Should I include tests in a take-home assignment?
Yes. A few meaningful tests for key functions are a simple way to show professional habits and usually impress reviewers.

### (Scenario: analyst confused by terms) What is the difference between unit tests and data quality tests?
Unit tests check code with small controlled inputs; data quality tests check real datasets for problems such as duplicates, missing values and unexpected ranges.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Do data scientists really need to write unit tests?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "In teams where code is reused, scheduled or deployed, yes. Tests catch silent errors and make changes safe. For one-off exploration, they are less important."
      }
    },
    {
      "@type": "Question",
      "name": "What should I test first?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Start with data transformations and feature calculations, especially edge cases such as missing values, duplicates and boundary dates."
      }
    },
    {
      "@type": "Question",
      "name": "How do I test machine learning models?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Test shapes and types, determinism with fixed seeds, the ability to overfit tiny data, invariance and directional expectations, and consistency between training and serving."
      }
    },
    {
      "@type": "Question",
      "name": "Should I include tests in a take-home assignment?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. A few meaningful tests for key functions are a simple way to show professional habits and usually impress reviewers."
      }
    },
    {
      "@type": "Question",
      "name": "What is the difference between unit tests and data quality tests?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Unit tests check code with small controlled inputs; data quality tests check real datasets for problems such as duplicates, missing values and unexpected ranges."
      }
    }
  ]
}
</script>
