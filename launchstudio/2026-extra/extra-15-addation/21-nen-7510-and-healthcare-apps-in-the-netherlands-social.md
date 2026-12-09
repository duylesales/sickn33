🩺 How a speech therapy app got ready for NEN 7510: the sequence

STEP 0: THE APP
Annemiek Dekker, a speech therapist in Enschede, built Logopedieplan with Lovable and Supabase. Therapists plan treatment, write session notes, share home exercises with patients and parents and produce progress reports for referring doctors. Three practices used it.

STEP 1: THE OPPORTUNITY
A regional chain of twelve practices wanted to adopt it, subject to a supplier assessment referencing NEN 7510.

STEP 2: THE QUESTIONNAIRE EXPOSES THE GAPS
• Every therapist could see every patient, including children treated by colleagues
• No MFA, and sessions lasted thirty days
• Nothing recorded who viewed a patient's notes
• Exercise videos for children in a public storage bucket
• An AI note summary calling a US endpoint without a processing agreement
• Real patient data copied into the staging project

STEP 3: FIRST THING FIRST
LaunchStudio deleted the patient data from staging and replaced it with synthetic records.

STEP 4: THE REBUILD (17 business days, €6,600)
• Therapists see only patients in their caseload, practice managers get defined extra rights
• Mandatory MFA with shorter sessions
• An append-only access log for every view and change, with a screen for answering patient access requests
• Private storage with signed links for exercise videos
• The AI summary on an EU endpoint, with a processing agreement, no training use and therapist review before saving
• Hosting in Frankfurt with tested point-in-time recovery
• Controls mapped to NEN 7510 themes in a supplier security document

STEP 5: THE OUTCOME
A one-year pilot with the chain, certification planned for year two. Around 70 therapists today. The access log has already answered parents' questions about who viewed their child's file, twice.

"I knew how to treat patients and protect their privacy in a practice. I didn't know what that meant in a database until LaunchStudio showed me." - Annemiek Dekker

Building for healthcare?

https://launchstudio.eu/en/blog/nen-7510-and-healthcare-apps-in-the-netherlands

#NEN7510 #HealthTech #GDPR #Supabase #AIFounder #LaunchStudio #Manifera
