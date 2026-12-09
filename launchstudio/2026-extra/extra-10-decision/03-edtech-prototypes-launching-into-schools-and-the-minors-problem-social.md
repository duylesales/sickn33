CASE FILE: The homework app whose real customer was the school

SUBJECT: Huiswerkmaatje, an AI-assisted homework helper built in Lovable by Iris Bakker, piloted informally with two enthusiastic teachers and their classes in Rotterdam.

TRIGGER: One teacher took it to her school's formal approval process. The data protection officer sent back a two-page questionnaire: hosting location, sub-processor list, retention policy, deletion process, and whether the product relied on parental consent or a processor agreement with the school.

EVIDENCE:
- The Supabase project was hosted outside the EU by default.
- No deletion workflow at all: accounts and homework history persisted indefinitely.
- No sub-processor list, because nobody had assembled one.
- Onboarding built entirely around collecting parental consent, the wrong mechanism, since the school needed a processor agreement and remained the data controller itself.

REMEDY (Launch Ready Package, live in 14 business days, €2,900):
- Hosting moved to an EU region.
- A genuine account-and-data deletion flow, triggered by the school's own student information system.
- Consent collection replaced with a lightweight parental notification screen.
- A sub-processor list and template data processing agreement the DPO could review directly.

VERDICT: Passed the school's procurement review on the second submission. Now used across four classes, with the same documentation reused for a second school pilot without rework.

STATEMENT: "I built the app for the kids. I hadn't understood I also needed to build the paperwork for the school, and that the paperwork determined whether the kids ever got to use it at all." - Iris Bakker

If a school's DPO sent you that questionnaire today, how many answers could you give?

https://launchstudio.eu/en/blog/edtech-prototypes-launching-into-schools-and-the-minors-problem

#EdTech #GDPR #StartupFounders #Compliance #LaunchStudio #Manifera
