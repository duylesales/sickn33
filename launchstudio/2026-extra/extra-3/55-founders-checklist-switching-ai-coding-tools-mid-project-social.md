WerkUrenApp after a mid-project tool switch, in numbers.

One product
Teun Willemsen, a founder in Nijmegen, runs WerkUrenApp, an AI tool tracking billable hours for small freelance consultancies.

Two AI coding tools
He started with Bolt, then switched to Cursor partway through for finer control over features Bolt handled less flexibly. Several newer features were built with Cursor on top of the Bolt-generated foundation.

One mention
Teun brought up the tool switch during LaunchStudio's initial scoping, and that prompted a targeted check.

Two authentication patterns
The Bolt-generated sections and the Cursor-generated sections verified authentication in two genuinely different, inconsistent ways.

Zero broken individually
Neither pattern was broken on its own. The inconsistency itself was the problem: it was unclear which one represented the product's real security posture, a trap for any future maintenance that assumed one pattern applied everywhere.

One standard
Authentication handling standardised across old and new sections to a single, consistent, verified pattern.

4 business days, €1,000
Mixed-origin authentication consistency review.

"I switched tools because Cursor genuinely worked better for what I needed next, which was the right call functionally. It never occurred to me to specifically check whether the new code followed the same security pattern as what Bolt had already built, and it turned out it didn't, quietly, in a way nothing in my own testing would have caught." - Teun Willemsen

Switched AI tools mid-project? Does your new code follow the same security patterns as the old?

https://launchstudio.eu/en/blog/founders-checklist-switching-ai-coding-tools-mid-project

#AINativeFounder #LaunchStudio #Manifera #DevTools #CodeReview
