---
Title: "Software Engineering Skills for Data Scientists: What Teams Expect Beyond the Notebook"
Keywords: software engineering skills for data scientists, data scientist coding skills, production code data science, git and packaging for data science, junior data scientist expectations
Buyer Stage: Consideration
Target Persona: A (Student or recent graduate)
Content Format: Skills Guide
---

# Software Engineering Skills for Data Scientists: What Teams Expect Beyond the Notebook

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Software Engineering Skills for Data Scientists: What Teams Expect Beyond the Notebook",
  "description": "A guide for graduates and junior data scientists on the software engineering skills employers expect: version control, project structure, packaging, environments, testing, code review, readability, configuration, logging, containers and CI, with practical ways to build and show them.",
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
  "datePublished": "2028-03-21",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/software-engineering-skills-for-data-scientists"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Software engineering"
    },
    {
      "@type": "Thing",
      "name": "Data science"
    },
    {
      "@type": "Thing",
      "name": "Code quality"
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
      "name": "Docker documentation",
      "url": "https://docs.docker.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "pytest documentation",
      "url": "https://docs.pytest.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "Google Engineering Practices: Code Review",
      "url": "https://google.github.io/eng-practices/review/"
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
      "name": "Sculley et al. (2015), Hidden Technical Debt in Machine Learning Systems",
      "url": "https://papers.nips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems"
    },
    {
      "@type": "CreativeWork",
      "name": "Stack Overflow Developer Survey 2025",
      "url": "https://survey.stackoverflow.co/2025/"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "Git"
    },
    {
      "@type": "Thing",
      "name": "Python packaging"
    },
    {
      "@type": "Thing",
      "name": "Docker"
    },
    {
      "@type": "Thing",
      "name": "Continuous integration"
    },
    {
      "@type": "Thing",
      "name": "Code review"
    },
    {
      "@type": "Organization",
      "name": "Software Carpentry"
    },
    {
      "@type": "Organization",
      "name": "The Turing Way"
    }
  ]
}
</script>

Data science education has traditionally focused on mathematics, statistics and modelling. Graduates leave university able to tune a gradient boosting model, interpret a regression and build a neural network. What many find in their first job is that a large part of the work, and a large part of what colleagues judge them on, has little to do with modelling. It is about writing code others can read, reproduce, review, test and deploy.

Employers across the Netherlands and Europe increasingly describe this expectation in job ads with phrases like "strong software engineering skills", "production-quality code" or "comfortable working in a codebase". In interviews, they look at your GitHub, ask how you structure projects and sometimes ask you to work in an existing repository. Data scientists who combine statistical depth with solid software engineering habits are among the most sought-after candidates, because they can take ideas from exploration to production without a full rewrite by engineers.

This guide explains which software engineering skills matter most for data scientists, why they matter, and how to build and demonstrate them as a graduate or junior.

## Why Software Engineering Matters for Data Scientists

The paper by Sculley and colleagues on hidden technical debt in machine learning systems argued that ML systems accumulate debt in ways ordinary software does not: tangled data dependencies, glue code, pipeline jungles and configuration sprawl. Much of that debt arises because data science code is written quickly for exploration and then reused in production without being restructured.

Software engineering skills are the antidote. They make code understandable to colleagues, safe to change, reproducible months later and deployable without heroics. In practice, teams value them because:

- **Collaboration.** Several people work on the same code. Without shared conventions, code becomes a tangle.
- **Reproducibility.** Results must be reproducible for audits, debugging and trust.
- **Maintenance.** Models and pipelines run for years and must be updated as data and requirements change.
- **Handover.** Work must outlive any single person's involvement.

## Version Control With Git

Git is non-negotiable in professional data work. The Stack Overflow Developer Survey consistently shows that the vast majority of professional developers use Git, and data teams are no exception.

Beyond the basic commands, employers expect you to:

- **Commit often with meaningful messages.** "Fix leakage in churn features" is useful; "update" is not.
- **Work on branches** and merge through pull requests.
- **Resolve merge conflicts** calmly.
- **Keep large data files and secrets out of the repository.** Use a `.gitignore` file and appropriate tools for data and model versioning.
- **Handle notebooks thoughtfully.** Notebook outputs create noisy diffs; many teams clear outputs before committing or use tools that make notebook diffs readable.

Software Carpentry's lessons on version control are a good starting point if you have only used Git superficially.

## Project Structure

A clear project structure helps others find things and makes code easier to test and reuse. While conventions vary, a typical data science project might separate:

- Source code in a package directory, with modules for data loading, features, models and evaluation.
- Notebooks for exploration and reporting, importing functions from the package.
- Tests in their own directory.
- Configuration files for parameters and paths.
- Documentation, including a README explaining how to set up and run the project.

The key principle is that reusable logic lives in importable modules, not only in notebooks. This makes testing possible and reduces duplication.

## Writing Readable Code

Readable code is code a colleague can understand quickly. It matters because code is read far more often than it is written. Habits that improve readability include:

- **Descriptive names.** `customer_tenure_months` is clearer than `x2`.
- **Small functions** that do one thing.
- **Consistent formatting,** often enforced automatically with a formatter.
- **Type hints** that make inputs and outputs explicit. The Python documentation explains type hints and how tools use them.
- **Docstrings** for functions whose purpose or parameters are not obvious.
- **Avoiding magic numbers.** Name thresholds and constants, and explain where they come from.

Linters and formatters automate much of this. Using them in your projects signals professionalism and reduces debates in code review.

## Environments and Dependencies

"It works on my machine" is a classic problem. Python projects depend on specific versions of libraries, and different projects often need different versions. Professional data scientists manage this with virtual environments and dependency files that pin versions.

Good practice includes creating a separate environment for each project, recording dependencies in a file, pinning versions for reproducibility, and documenting how to recreate the environment. Containers, described in the Docker documentation, go further by packaging the operating system, Python and libraries together, which is common for deployment.

Being able to say "anyone can reproduce my results by running these two commands" is a strong statement in an interview.

## Packaging Your Code

Turning your project code into an installable Python package allows notebooks, scripts, tests and other projects to import it cleanly. The Python packaging ecosystem has standard configuration files for this. You do not need to publish your package publicly; installing it in development mode in your own environment is enough to make imports work consistently.

Packaging may seem like overhead for small projects, but it pays off quickly as projects grow, and it is a skill employers notice.

## Configuration Management

Hard-coding paths, thresholds, dates and credentials into code makes it fragile. Professional projects separate configuration from code, using configuration files or environment variables. This allows the same code to run in development, testing and production with different settings, and makes it clear which parameters an experiment used.

Secrets such as database passwords and API keys must never be committed to version control. They should come from environment variables or secret management systems.

## Testing

Testing deserves its own guide, but in short, employers expect data scientists to test important functions, particularly data transformations and feature calculations, using frameworks such as pytest. Tests catch silent errors, make refactoring safe and document expected behaviour. The pytest documentation is approachable for beginners.

## Code Review

In most teams, code is reviewed by colleagues before it is merged. Google's engineering practices documentation on code review describes the goals: improving code health over time, sharing knowledge and catching problems. For data scientists, review often includes questions about methodology as well as code.

Being a good participant in code review means submitting small, focused pull requests with clear descriptions, responding to feedback constructively, and reviewing others' code with respect and specific suggestions. Graduates who handle review well integrate into teams quickly.

## Logging and Error Handling

Print statements are fine for exploration, but production code needs logging. Python's logging module, described in the Python documentation, lets you record information at different levels, direct it to files or monitoring systems and control verbosity.

Error handling matters too. Code that fails should fail clearly, with messages that help diagnose the problem. Silent failures, such as catching all exceptions and continuing, are dangerous in data pipelines because they produce incomplete results without warning.

## Continuous Integration

Continuous integration runs checks automatically when code is pushed: tests, linters, formatters and sometimes data checks. It prevents broken code from being merged and saves reviewers from catching basic issues manually.

Setting up a simple CI workflow on your portfolio projects is straightforward with common code hosting platforms, and it shows employers that you understand team workflows.

## Performance Awareness

Data scientists frequently work with large datasets. Basic performance awareness includes vectorising operations instead of looping over rows, choosing appropriate data types, reading only needed columns, and knowing when to move work into a database or distributed engine. Profiling tools help find bottlenecks. You do not need to optimise everything, but you should recognise when code is unnecessarily slow and know how to investigate.

## Documentation

A README that explains the purpose of a project, how to set it up, how to run it and where to find key results is the minimum. For team projects, documentation of data sources, assumptions, and decisions helps colleagues and your future self. The Turing Way offers guidance on documentation for reproducible research that applies equally to industry projects.

## Working With Engineers

Many data scientists work closely with software, data and ML engineers. Understanding their concerns, such as reliability, performance, security and maintainability, makes collaboration smoother. Data scientists who write clean, tested, well-structured code earn engineers' trust and often get more influence over how their models are deployed.

## How These Skills Differ by Role

Expectations vary. In product analytics roles, SQL quality, reproducible notebooks and clear documentation may matter most. In machine learning roles closer to production, packaging, testing, APIs and CI become essential. In research-oriented roles, reproducibility and experiment management dominate. Read job descriptions carefully to see which skills are emphasised.

## A Worked Example: From Notebook to Project

Imagine you built a churn model in a single notebook during a course. To turn it into a portfolio project that shows software engineering skills, you would:

1. Create a repository with a clear structure and a README.
2. Move data loading, feature engineering, training and evaluation into functions in a package.
3. Add a configuration file for paths and parameters.
4. Write tests for feature functions, including edge cases.
5. Pin dependencies and document environment setup.
6. Add a script that runs the full pipeline from raw data to evaluation report.
7. Set up CI to run tests and a linter.
8. Keep a slimmed-down notebook that imports the package to present results.
9. Optionally, add a Dockerfile and a simple API for predictions.

The modelling is the same as before. What changes is that someone else can now understand, reproduce and extend your work. That is exactly what employers want to see.

## How Employers Assess These Skills

**Portfolio review.** Interviewers browse your repositories, looking at structure, commit history, tests and README quality.

**Take-home assignments.** Submissions with clean structure, tests and clear instructions stand out.

**Pair programming.** You may be asked to extend or refactor code in an existing repository, showing how you navigate unfamiliar code.

**Questions.** How do you structure a project? How do you make results reproducible? Tell us about a code review that changed your approach.

## Learning Resources

Software Carpentry offers free lessons on Git, the shell and programming practices for researchers and analysts.

The Turing Way covers version control, reproducible environments, testing and documentation.

The Python documentation explains modules, packaging, logging and type hints.

The Docker documentation explains containers for reproducible environments.

The pytest documentation covers testing basics and advanced features.

Google's engineering practices documentation on code review explains how to give and receive reviews.

Sculley and colleagues' paper on hidden technical debt explains why these skills matter for ML systems specifically.

## The Shell and Working on Remote Machines

Many data scientists first meet the command line when they need to run something on a server or in the cloud. Comfort with the shell, navigating directories, inspecting files, running scripts, managing processes and connecting to remote machines, saves a great deal of time. Training jobs often run on remote machines with GPUs, and data often lives on servers that cannot be accessed through a graphical interface.

Software Carpentry's lesson on the Unix shell is a good introduction. Even a few hours of practice with basic commands, pipes and simple scripts makes you noticeably more effective, and it removes a common source of anxiety in the first weeks of a new job.

## Working in an Existing Codebase

Most graduates start their careers working in code that already exists, written by people who may have left the team. Reading unfamiliar code is a skill in its own right. Useful habits include starting from the entry points, such as the main pipeline script or API, and following the flow; reading tests to understand expected behaviour; running the code locally with small inputs; and asking colleagues targeted questions after trying to understand something yourself.

When you change existing code, keep changes small and focused, follow the conventions already used, and add tests around the behaviour you are modifying. Large rewrites by new team members are rarely welcome, however well intentioned. Small improvements that make code easier to work with are appreciated, and they build trust that eventually lets you propose bigger changes.

## Data-Specific Engineering Habits

Some engineering habits are particular to data work. Validate inputs at the boundaries of your code, especially when reading external files or tables, so that problems are caught early with clear messages. Make data processing idempotent, so that running a step twice does not duplicate results. Keep raw data immutable and write derived data to separate locations, so that you can always reprocess from the original. Record where each dataset came from and how it was produced, so that results can be traced.

These habits prevent many of the most painful problems in data projects: corrupted datasets, results that cannot be reproduced and pipelines that break unpredictably. Mentioning them in interviews shows that you understand the specific risks of data engineering, not only general programming.

## Security Basics

Data scientists handle sensitive data more often than many software engineers. Basic security habits are therefore important: never commit credentials, use secure connections to databases, limit access to personal data to what a task requires, avoid copying production data to personal laptops, and follow your organisation's policies on data handling. In Europe, the GDPR makes careless handling of personal data a legal as well as an ethical risk. Showing awareness of these issues in interviews signals maturity, particularly for roles in finance, healthcare and the public sector.

## Learning From Engineers Around You

The fastest way to improve your software engineering skills in a job is to learn from the engineers around you. Ask to pair with them on tasks, read their pull requests, and ask why they made particular choices. Most engineers are happy to explain, especially to colleagues who show genuine interest and apply what they learn. Over time, you will absorb conventions and patterns that no course teaches, and you will become the data scientist engineers like working with.

## A Self-Assessment Checklist

Before applying for your first data role, ask yourself whether you can do the following without looking anything up: create a branch, commit, push and open a pull request; resolve a simple merge conflict; set up a virtual environment from a dependency file; structure a project with a package, tests and notebooks; write a pytest test with a fixture; configure a script with a file or environment variables instead of hard-coded values; add logging to a function; and write a README that lets a stranger run your project. If you can tick most of these, you already have a solid foundation. If not, each item takes only a few hours to learn, and together they will change how employers see your work.

## Key Takeaways

- Software engineering skills for data scientists include Git, project structure, readable code, environments, packaging, configuration, testing, code review, logging and CI.
- These skills make work reproducible, maintainable and deployable, which employers value highly.
- Move reusable logic from notebooks into tested modules.
- A portfolio project restructured from a notebook into a clean, tested repository is strong evidence.
- Expectations vary by role; read job descriptions to see which skills matter most.

## Where to Start

Choose your best notebook project and restructure it into a clean repository with a package, tests, pinned dependencies and CI.

When you are ready, browse junior data science and ML roles across the Netherlands that value strong engineering habits, filtered by city and distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: graduate with strong statistics) Do data scientists need to be software engineers?
Not full software engineers, but they need solid engineering habits: version control, clean structure, testing, environments and code review, especially in teams that deploy models.

### (Scenario: student with notebook-only projects) Are notebooks bad practice?
No. Notebooks are great for exploration and presentation. Problems arise when all logic stays in notebooks; move reusable code into modules.

### (Scenario: candidate preparing a portfolio) Which software engineering skill impresses employers most?
A clean, reproducible repository with tests, pinned dependencies and a clear README usually impresses more than any single advanced technique.

### (Scenario: junior data scientist) How do I get better at code review?
Submit small pull requests with clear descriptions, respond to feedback openly, and review others' code with specific, respectful suggestions.

### (Scenario: graduate choosing what to learn) Should I learn Docker as a data scientist?
Basic Docker knowledge is useful, especially for roles close to deployment, because containers make environments reproducible and portable.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Do data scientists need to be software engineers?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Not full software engineers, but they need solid engineering habits: version control, clean structure, testing, environments and code review, especially in teams that deploy models."
      }
    },
    {
      "@type": "Question",
      "name": "Are notebooks bad practice?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No. Notebooks are great for exploration and presentation. Problems arise when all logic stays in notebooks; move reusable code into modules."
      }
    },
    {
      "@type": "Question",
      "name": "Which software engineering skill impresses employers most?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A clean, reproducible repository with tests, pinned dependencies and a clear README usually impresses more than any single advanced technique."
      }
    },
    {
      "@type": "Question",
      "name": "How do I get better at code review?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Submit small pull requests with clear descriptions, respond to feedback openly, and review others' code with specific, respectful suggestions."
      }
    },
    {
      "@type": "Question",
      "name": "Should I learn Docker as a data scientist?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Basic Docker knowledge is useful, especially for roles close to deployment, because containers make environments reproducible and portable."
      }
    }
  ]
}
</script>
