CASE FILE: An analytics tool that knew every student's name

SUBJECT: LeerVolg, an e-learning progress tracking SaaS used by schools, built with Cursor by Tygo Peters, a founder in Wageningen.

ACTION: To understand engagement, Tygo added a popular third-party analytics tool to track lesson completions and quiz attempts, following the AI-generated integration exactly as suggested. The dashboard filled with useful data immediately.

EVIDENCE:
- Every tracked event sent the full student name and email address as standard event properties.
- That data was already attached to the user object the tracking call referenced.
- Nothing in the setup flagged it.
- Full names and emails of minors sat inside a third-party analytics platform.
- No data processing agreement covered that use, and the vendor's handling of student information had never been reviewed.

REMEDY (LaunchStudio, analytics audit, identifier hashing and vendor data-flow documentation, 5 business days, €850):
- Every analytics call in the codebase audited.
- Identifying fields replaced with a hashed, non-reversible student identifier.
- The mapping between identifier and real student records kept in LeerVolg's own database, out of the vendor's reach.
- Dashboard metrics working exactly as before.

VERDICT: Zero personally identifiable student data in analytics, with documentation of exactly what leaves the platform, ready for any school's data protection review.

STATEMENT: "I would never have knowingly sent student names to a third-party tool. The fact that it happened automatically, without anyone deciding it, was the scariest part." - Tygo Peters

What personal data are your analytics events sending without anyone deciding it?

https://launchstudio.eu/en/blog/usage-analytics-privacy-safe-ai-saas

#AINativeFounder #LaunchStudio #Manifera #DataPrivacy #EdTech
