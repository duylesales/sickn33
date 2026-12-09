A "low-risk" benchmarking feature that leaked another customer's data. HRDashboard, before and after.

Sander Kuijper, a former HR consultant in Amersfoort, built HRDashboard with Lovable: a B2B SaaS tool giving HR teams at small and mid-sized companies one view of employee onboarding across multiple internal systems. At launch, data isolation across its dozen initial customer organisations was verified during production hardening.

Eight months later he added cross-organisation benchmarking: anonymised, aggregated comparisons against similar-sized companies. He built it himself with Lovable's help, without bringing LaunchStudio back in, because it seemed small and self-contained.

A routine follow-up review, prompted by his growing customer count, re-tested tenant isolation across the larger feature set.

BEFORE ➜ AFTER

"It's just showing an aggregate number" ➜ An aggregation query that exposed enough granular detail to reconstruct data
A technically sophisticated user could reverse-engineer specific, non-anonymised data points from another real customer ➜ Aggregation logic that properly anonymises without exposing reconstructable detail
Testing that the feature worked ➜ A dedicated re-test of isolation itself
A gap open for several months ➜ Closed: targeted tenant isolation re-audit and remediation, 6 business days, €1,750

"I genuinely thought a comparison feature was about as low-risk as a new feature could be - it wasn't even showing individual data on its face. It took a dedicated re-test of isolation specifically, not just testing that the feature worked, to find that the aggregation itself was leaking more than it appeared to on the surface." - Sander Kuijper

When did you last re-test tenant isolation after adding a feature?

https://launchstudio.eu/en/blog/multi-tenant-data-isolation-explicit-enforcement

#SaaSFounder #LaunchStudio #Manifera #AISecure #B2BSaaS
