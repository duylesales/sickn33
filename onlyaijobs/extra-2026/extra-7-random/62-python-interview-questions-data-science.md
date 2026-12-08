---
Title: "Python Interview Questions for Data Science: Core Language, pandas and Practical Coding"
Keywords: python interview questions for data science, python data science interview, pandas interview questions, python coding test data analyst, numpy interview questions
Buyer Stage: Consideration
Target Persona: A (Student or recent graduate)
Content Format: Skills Guide
---

# Python Interview Questions for Data Science: Core Language, pandas and Practical Coding

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Python Interview Questions for Data Science: Core Language, pandas and Practical Coding",
  "description": "A guide to Python interview questions for data science roles: core language concepts, data structures, functions and comprehensions, object-oriented basics, NumPy and pandas operations, performance, testing and code quality, typical live coding tasks, and how students and graduates can prepare effectively.",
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
  "datePublished": "2028-05-10",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/python-interview-questions-data-science"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Python programming"
    },
    {
      "@type": "Thing",
      "name": "Data science interviews"
    },
    {
      "@type": "Thing",
      "name": "pandas"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "Python documentation",
      "url": "https://docs.python.org/3/"
    },
    {
      "@type": "CreativeWork",
      "name": "pandas documentation",
      "url": "https://pandas.pydata.org/docs/"
    },
    {
      "@type": "CreativeWork",
      "name": "Polars documentation",
      "url": "https://docs.pola.rs/"
    },
    {
      "@type": "CreativeWork",
      "name": "pytest documentation",
      "url": "https://docs.pytest.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "scikit-learn documentation",
      "url": "https://scikit-learn.org/stable/"
    },
    {
      "@type": "CreativeWork",
      "name": "Jupyter",
      "url": "https://jupyter.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "HackerRank",
      "url": "https://www.hackerrank.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "Pydantic documentation",
      "url": "https://docs.pydantic.dev/"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "NumPy"
    },
    {
      "@type": "Thing",
      "name": "pandas"
    },
    {
      "@type": "Thing",
      "name": "List comprehensions"
    },
    {
      "@type": "Thing",
      "name": "Vectorisation"
    },
    {
      "@type": "Thing",
      "name": "pytest"
    },
    {
      "@type": "Thing",
      "name": "Jupyter"
    }
  ]
}
</script>

Python is the dominant language in data science. Almost every hiring process for data scientists, data analysts, ML engineers and data engineers includes Python questions, whether in a live coding session, an online test or a take-home assignment. For students and graduates, these questions can be a hurdle: university courses often teach Python through notebooks and specific libraries, while interviews test whether you understand the language itself, can manipulate data efficiently and can write clean, correct code under time pressure.

Python interview questions for data science typically fall into several groups: core language features, data structures, functions and iteration, object-oriented basics, NumPy and pandas, performance, and code quality and testing. Interviewers also give practical tasks, such as cleaning a dataset, computing aggregates or implementing a simple metric, to see how you work.

This guide covers common questions in each area, typical coding tasks, and how to prepare. The official Python documentation and tutorial, and the pandas documentation, are the best references, and online practice platforms such as HackerRank offer exercises in a format similar to many online tests.

## Core Language Concepts

**What are Python's main built-in data types?** Numbers (int, float, complex), strings, booleans, None, and collections: lists, tuples, dictionaries and sets. Knowing when to use each is a common interview topic.

**What is the difference between mutable and immutable objects?** Mutable objects, such as lists, dictionaries and sets, can be changed after creation. Immutable objects, such as integers, strings and tuples, cannot. This matters for function arguments, dictionary keys, which must be hashable and therefore usually immutable, and unexpected side effects.

**What is the difference between "is" and "=="?** "==" compares values; "is" checks whether two names refer to the same object. Use "is" mainly for comparisons with None.

**How does Python handle variable assignment and references?** Variables are names bound to objects. Assigning one variable to another creates a new reference to the same object, not a copy. Modifying a mutable object through one reference affects all references. Copies can be shallow, copying the outer container, or deep, copying nested objects too.

**What is a common pitfall with default arguments?** Mutable default arguments, such as an empty list, are created once when the function is defined and shared across calls. Use None as the default and create a new object inside the function.

## Data Structures

**When would you use a list, tuple, set or dictionary?** Lists for ordered, changeable sequences; tuples for fixed collections, such as records or dictionary keys; sets for unique items and fast membership tests; dictionaries for key-value lookups.

**What is the time complexity of common operations?** Membership tests are on average constant time for sets and dictionaries but linear for lists. Appending to a list is amortised constant time; inserting at the beginning is linear. Interviewers ask this to see whether you choose efficient structures.

**How do you count occurrences of items efficiently?** Use a dictionary or collections.Counter. For grouping, collections.defaultdict is convenient.

**How do you sort a list of dictionaries by a key?** Use sorted with a key function, for example a lambda that returns the relevant field, and the reverse argument for descending order.

## Functions, Iteration and Comprehensions

**What are list, dictionary and set comprehensions?** Concise syntax for creating collections from iterables, optionally with conditions. They are often clearer and faster than equivalent loops, but overly complex comprehensions harm readability.

**What is the difference between a list comprehension and a generator expression?** A list comprehension builds the whole list in memory; a generator expression produces items lazily, one at a time, saving memory for large data.

**What are generators, and when are they useful?** Functions that use yield to produce values one at a time, maintaining state between calls. They are useful for processing large files or streams without loading everything into memory.

**What are `*args` and `**kwargs`?** Syntax for accepting variable numbers of positional and keyword arguments in functions. They are common in wrappers and flexible APIs.

**What are lambda functions?** Small anonymous functions defined in one expression, often used as key functions in sorting or in simple transformations.

**What is a decorator?** A function that takes another function and returns a modified version, used for logging, timing, caching and access control. Knowing the concept is often enough for data science roles.

## Object-Oriented Basics

**What are classes and objects?** Classes define a blueprint with attributes and methods; objects are instances. Data scientists use classes to organise code, for example custom transformers or data loaders.

**What is the purpose of `__init__`?** It initialises a new object's attributes when the object is created.

**What are dataclasses?** A convenient way to define classes that mainly store data, automatically generating methods such as `__init__` and `__repr__`. Libraries such as Pydantic go further with validation of data types, useful for configuration and API inputs.

**What is inheritance, and how is it used in data science libraries?** A class can inherit attributes and methods from another. For example, custom estimators in scikit-learn follow conventions by inheriting from base classes and implementing fit and transform or predict methods.

## Exceptions and Files

**How do you handle errors in Python?** With try and except blocks, catching specific exceptions rather than all exceptions, and using finally or context managers for clean-up. Raise informative exceptions when inputs are invalid.

**What is a context manager?** An object used with the "with" statement that sets up and tears down resources, such as opening and closing files automatically, even when errors occur.


## NumPy Questions

**What is NumPy, and why is it faster than Python lists?** NumPy provides n-dimensional arrays of fixed type stored in contiguous memory, with operations implemented in compiled code. Vectorised operations on arrays avoid Python-level loops, making numerical computation much faster.

**What is broadcasting?** Rules that allow operations between arrays of different shapes by virtually expanding dimensions where compatible, such as adding a vector to each row of a matrix. Understanding broadcasting prevents shape errors and enables concise code.

**What is the difference between a view and a copy in NumPy?** Slicing often returns a view that shares memory with the original array, so modifying it changes the original. Some operations return copies. Knowing which helps avoid unintended modifications.

**How do you compute statistics along an axis?** Functions such as mean, sum and std take an axis argument: axis 0 operates down columns, axis 1 across rows for two-dimensional arrays.

## pandas Questions

**What are Series and DataFrames?** A Series is a one-dimensional labelled array; a DataFrame is a two-dimensional table of columns, each a Series, with row and column labels.

**How do you select data in pandas?** By column name with brackets, by label with loc, by position with iloc, and by boolean conditions for filtering. Combining conditions requires parentheses and the & and | operators.

**How do you handle missing values?** Detect them with isna, then drop them with dropna or fill them with fillna, choosing a strategy based on the data and analysis. Be aware that some operations skip missing values by default.

**How does groupby work?** It splits data into groups based on one or more keys, applies a function to each group, such as sum, mean or a custom aggregation, and combines the results. Named aggregations with agg make outputs clear.

**What are the different types of merges?** Inner, left, right and outer joins, as in SQL. A common pitfall is merging on keys that are not unique, which duplicates rows. Checking row counts before and after merges, or using the validate argument, catches this.

**How do you reshape data?** With pivot and pivot_table to go from long to wide format, melt to go from wide to long, and stack and unstack for multi-level indices.

**How do you work with dates and times?** Convert columns with to_datetime, use the dt accessor for components, set a datetime index for time series, and use resample for aggregating by time period and rolling for moving windows. Be careful with time zones.

**What is the `SettingWithCopyWarning`?** A warning that you might be modifying a copy rather than the original DataFrame, often after chained indexing. Use loc for assignments and copy explicitly when you intend to work on a separate DataFrame. Recent pandas versions introduce copy-on-write behaviour, described in the documentation, which changes how this works.

**Why should you avoid iterating over rows?** Row-wise loops, including iterrows and many uses of apply, are slow. Vectorised operations on whole columns are usually much faster and clearer.

## Performance

**How do you profile Python code?** Use timing tools for small snippets, profilers for whole programs, and memory profilers for memory issues. Measure before optimising.

**How can you reduce memory usage in pandas?** Use appropriate data types, such as smaller integer types and categorical types for repeated strings, load only needed columns and process large files in chunks.

**When would you consider alternatives to pandas?** For large datasets or performance-critical pipelines, libraries such as Polars, a DataFrame library with a query optimiser and parallel execution, can be much faster. For very large data, distributed frameworks or databases may be more appropriate.

## Code Quality and Testing

**How do you write clean, maintainable Python code?** Use clear names, small functions with single responsibilities, docstrings for non-obvious logic, consistent formatting following the PEP 8 style guide, and type hints for clarity. Avoid deeply nested logic and duplicated code.

**How do you test data science code?** Write unit tests for functions that transform data or compute metrics, using small inputs with known outputs. pytest is the most common testing framework. Test edge cases, such as empty inputs or missing values. For notebooks, move reusable logic into modules that can be tested.

**What are virtual environments, and why use them?** Isolated environments with their own packages and versions, preventing conflicts between projects and making work reproducible. Record dependencies in a requirements or project file.

## Typical Coding Tasks

Interviewers often give practical tasks rather than isolated questions. Common examples include:

- **Data cleaning.** Given a messy CSV with inconsistent formats and missing values, clean it and compute summary statistics.
- **Aggregation.** Compute the top products by revenue per month, or the average session length per user segment.
- **Joins and reconciliation.** Combine two datasets and find records that do not match.
- **Time windows.** Compute rolling averages or count events within a time window per user.
- **Metrics from scratch.** Implement precision, recall or a moving average without libraries.
- **String processing.** Parse log lines or extract fields from text.
- **Simple algorithms.** Find duplicates, count frequencies, merge intervals or implement a basic sampling function.

For each task, clarify inputs and expected output, consider edge cases, write a clear solution, test it on small examples and discuss complexity and possible improvements.

## A Worked Example: Top Customers per Month

Imagine the task: "Given a DataFrame of orders with customer ID, order date and amount, find the top three customers by total amount for each month."

A strong candidate first asks: Should ties be handled in a specific way? Are there refunds with negative amounts? Is the date column already a datetime? They then convert dates, create a month column, group by month and customer to sum amounts, sort within each month by total and take the top three per month, for example using a groupby followed by head or a rank function. They test on a tiny example with known results, including a tie and a month with fewer than three customers. Finally, they mention that for very large data they might push the computation into SQL or use a faster library.

The interviewer sees clarifying questions, correct use of pandas, testing and awareness of scale, which is exactly what they are looking for.

## Notebooks Versus Scripts

Data scientists often work in Jupyter notebooks, which are excellent for exploration and communication. Interviewers may ask how you move from notebook to production code. Strong answers mention extracting reusable functions into modules, adding tests, avoiding hidden state from out-of-order cell execution, parameterising inputs and using version control. Showing that you understand the limits of notebooks signals maturity.

## How to Prepare

Work through the official Python tutorial if your fundamentals are shaky. Practise data manipulation with pandas on real datasets, solving the kinds of tasks listed above. Do timed exercises on practice platforms to get used to online tests. Write small functions with pytest tests. Review your own past code and refactor it for clarity.

Practise solving tasks both with pandas and in plain Python, because some interviews restrict libraries. Explain your code aloud as you write it, as you would in a live interview.

## Questions on Python and SQL Together

Data science roles combine Python with SQL. **When would you compute something in SQL rather than pandas?** When data lives in a database and is large, filtering and aggregating in SQL reduces data transfer and uses the database's optimisation. Pandas is convenient for further analysis, visualisation and modelling on smaller results. **How do you run SQL from Python?** Through database drivers or libraries that return query results as DataFrames. Use parameterised queries rather than string formatting to avoid SQL injection and quoting errors.

## Questions on Working With scikit-learn

**How do you structure a modelling workflow in Python?** Load and split data, build a pipeline that combines preprocessing and the model so that transformations are fitted only on training data, tune hyperparameters with cross-validation and evaluate on a held-out test set. scikit-learn's Pipeline and ColumnTransformer make this straightforward and help prevent leakage. **Why use pipelines?** They keep preprocessing consistent between training and prediction, simplify cross-validation and make code easier to deploy.

## Common Mistakes in Python Interviews

- Using row-wise loops in pandas where vectorised operations would be simpler and faster.
- Forgetting to check for duplicate keys before merging.
- Modifying a list while iterating over it.
- Using mutable default arguments.
- Ignoring edge cases such as empty inputs, missing values or ties.
- Writing long, unstructured code without functions or tests.
- Not explaining reasoning while coding.

## Questions to Ask the Interviewer

At the end, ask about the team's Python stack and practices: Which libraries do you use most? How is code reviewed and tested? Do data scientists write production code or hand over to engineers? These questions show interest and help you understand the role.

## Questions on Python Internals Worth Knowing

**What is the global interpreter lock, and why does it matter for data science?** In the standard Python implementation, the global interpreter lock allows only one thread to execute Python bytecode at a time. CPU-bound pure Python code therefore does not speed up with threads, although libraries such as NumPy release the lock during heavy computation. For parallel CPU work, data scientists use multiprocessing, vectorised libraries or frameworks that parallelise internally. For waiting on input and output, such as API calls, threads or asynchronous code work well. **What are type hints, and are they enforced?** Type hints document expected types and help editors and static checkers find bugs, but Python does not enforce them at runtime unless you use validation libraries. They make data science code easier to read and maintain.

## Key Takeaways

- Python interview questions for data science cover core language concepts, data structures, functions, object-oriented basics, NumPy, pandas, performance and code quality.
- Know mutability, references, comprehensions, generators and the complexity of common operations.
- In pandas, master filtering, groupby, merges, reshaping, time series and missing values, and avoid row-wise loops.
- Practical tasks reward clarifying questions, clean code, testing on small examples and awareness of scale.
- Practise with real datasets, timed exercises and pytest tests, both with pandas and in plain Python.

## Where to Start

Take a public dataset, solve five realistic tasks such as top customers per month and rolling averages in pandas and in plain Python, and write a pytest test for each.

When you are ready, browse data scientist, data analyst and ML engineering roles across the Netherlands, filtered by city and distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: graduate with notebook experience) What Python topics are most important for data science interviews?
Core data structures and their complexity, comprehensions and functions, mutability and references, pandas operations such as filtering, grouping, merging and handling missing values, NumPy vectorisation, and writing clean, tested code.

### (Scenario: candidate facing a pandas question) How should I prepare for pandas interview questions?
Practise filtering, grouping, merging, reshaping, time series operations and missing value handling on real datasets, and understand how operations such as merges can duplicate rows.

### (Scenario: candidate asked to optimise code) How do I make slow pandas code faster?
Replace row-wise loops and apply with vectorised operations, use appropriate data types, filter early, avoid repeated concatenation and consider libraries such as Polars for large datasets.

### (Scenario: candidate in a live coding test) Can I use pandas in a Python coding interview?
Often yes, but ask first. Some interviews test plain Python to assess fundamentals, so be ready to solve data tasks with dictionaries, lists and loops as well.

### (Scenario: student planning practice) How much practice do I need before Python interviews?
Regular practice over several weeks on varied tasks, including timed exercises, data manipulation on real datasets and writing small tested functions, prepares most candidates well.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What Python topics are most important for data science interviews?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Core data structures and their complexity, comprehensions and functions, mutability and references, pandas operations such as filtering, grouping, merging and handling missing values, NumPy vectorisation, and writing clean, tested code."
      }
    },
    {
      "@type": "Question",
      "name": "How should I prepare for pandas interview questions?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Practise filtering, grouping, merging, reshaping, time series operations and missing value handling on real datasets, and understand how operations such as merges can duplicate rows."
      }
    },
    {
      "@type": "Question",
      "name": "How do I make slow pandas code faster?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Replace row-wise loops and apply with vectorised operations, use appropriate data types, filter early, avoid repeated concatenation and consider libraries such as Polars for large datasets."
      }
    },
    {
      "@type": "Question",
      "name": "Can I use pandas in a Python coding interview?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Often yes, but ask first. Some interviews test plain Python to assess fundamentals, so be ready to solve data tasks with dictionaries, lists and loops as well."
      }
    },
    {
      "@type": "Question",
      "name": "How much practice do I need before Python interviews?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Regular practice over several weeks on varied tasks, including timed exercises, data manipulation on real datasets and writing small tested functions, prepares most candidates well."
      }
    }
  ]
}
</script>
