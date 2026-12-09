🎬 "31 Criteria" (a dramatized scene, with real facts)

SCENE: A municipality in Drenthe. The external accessibility tester reads out the results for Vergunningloket.

TESTER: WCAG 2.1 AA was required before go-live. The portal fails on 31 criteria.
HANNA: Thirty-one?
TESTER: The document upload area is a styled div. I can't reach it with a keyboard.
TESTER: The form uses placeholders instead of labels. Errors are only red outlines.
TESTER: Focus outlines are removed everywhere. Your teal fails contrast on white.
TESTER: The confirmation dialog lets focus escape behind it. "Document uploaded" is silent for screen readers.
TESTER: Every page has the same title. And the lang attribute says English on Dutch pages.

Hanna Bakker, a former policy adviser, had built the portal with v0 and Supabase so residents of small municipalities could apply for event and terrace permits, upload documents and follow their application. It looked professional. It just wasn't usable for everyone.

CUT TO: LaunchStudio, 11 business days, €3,200.
• An accessible file input and button pattern for uploads
• Visible labels, autoComplete attributes and linked text errors on every step
• Radix dialogs restored with correct focus handling, plus a :focus-visible style everywhere
• A compliant teal in the design tokens
• Live regions announcing uploads and step changes, unique page titles, the right language
• Axe checks in the deployment pipeline and accessibility rules in the v0 project instructions

SCENE: The retest.
TESTER: No failures at level A or AA.

EPILOGUE: The municipality went live. Two neighbouring municipalities adopted Vergunningloket within the year, both citing the accessibility report.

HANNA: "v0 made the portal look professional. Making it usable for every resident was the part that actually won the contract."

Selling to the public sector?

https://launchstudio.eu/en/blog/wcag-accessibility-fixes-for-ai-built-apps

#WCAG #Accessibility #v0 #GovTech #AIFounder #LaunchStudio #Manifera
