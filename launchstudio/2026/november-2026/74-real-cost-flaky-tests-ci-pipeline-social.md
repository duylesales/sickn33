For eight days, Sanne's meal-plan export was broken, and the tests that should have caught it were being re-run until they passed.

Sanne runs a recipe planning app built with Bolt. Roughly one in three pull requests failed CI on the first run, almost always because of tests unrelated to the actual change. Her three engineers had quietly fallen into a habit: when a build failed, re-run it, don't investigate.

So when a genuine regression appeared in the meal-plan export feature, it looked like just another flaky failure. It slipped through undetected for eight days.

Sanne brought in LaunchStudio to stabilise the suite. The engineers went through the CI history to identify every genuinely flaky test, then found the root cause of each. Most came down to two things: race conditions in async data loading, and brittle CSS-class selectors that broke every time Bolt regenerated a component. The affected tests were rebuilt with stable wait conditions and accessible-role selectors. €2,100 with the Launch & Grow Package, in 8 business days.

The CI pass rate on unchanged code went from roughly 67% to over 98%. And within the first week, the team stopped re-running failed builds without looking.

When your CI fails, does your team investigate or just press re-run?

https://launchstudio.eu/en/blog/real-cost-flaky-tests-ci-pipeline

#LaunchStudio #Manifera #AISaaS #CICD #FlakyTests
