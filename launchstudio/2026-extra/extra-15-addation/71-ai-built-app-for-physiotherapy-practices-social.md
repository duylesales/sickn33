Oefenmaatje meets a practice chain's quality officer (dramatized, real facts)

WOUTER: I'm a physiotherapist with two practices near Utrecht. I built Oefenmaatje in Lovable and Supabase. Therapists put together home exercise programmes from a video library, patients follow them on their phones and log pain scores, and therapists see progress before the next appointment. We've used it for a year. Your chain of fourteen practices wants it.
QUALITY OFFICER: We do. Here's our list of requirements.
WOUTER: Go ahead.
QUALITY OFFICER: Who can see which patients?
WOUTER: Right now, every therapist in both my practices sees every patient.
QUALITY OFFICER: Where are the exercise videos and the photos patients upload of swelling?
WOUTER: In a public bucket.
QUALITY OFFICER: Access logs? MFA? A processing agreement?
WOUTER: None yet.
QUALITY OFFICER: What happens when a patient deletes their account?
WOUTER: Their treatment progress disappears. Which is part of the patient record. And our staging project has a copy of real patient data for testing.

Enter LaunchStudio. Over 17 business days, for €6,700:
- Data separated per practice, therapists restricted to their own patients, a logged "stand-in" mechanism for colleagues and defined rights for practice managers.
- Mandatory MFA for staff and an append-only access log for every view and change of patient data.
- Videos and photos moved to private storage with signed links.
- Patient account deletion redesigned to stop app access while keeping clinical data per the practice's retention obligations, with an export for practices.
- Synthetic data in staging, hosting in Frankfurt with tested point-in-time recovery.
- A security overview and data flow description for the chain's processing agreement.

Epilogue: the chain approved Oefenmaatje after the quality officer's review and rolled it out across all fourteen practices, reaching around 4,000 active patients within six months. Wouter is now discussing an integration with the chain's practice management system, starting from the documented data model.

"I built the app as a physiotherapist. Making it ready for other practices meant thinking like a guardian of other people's patient records." - Wouter Smit

Could your app answer that requirements list today?

https://launchstudio.eu/en/blog/ai-built-app-for-physiotherapy-practices

#HealthTech #Physiotherapy #GDPR #Supabase #AIFounder #LaunchStudio #Manifera
