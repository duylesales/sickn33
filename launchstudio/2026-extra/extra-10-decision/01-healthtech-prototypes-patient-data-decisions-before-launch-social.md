From "I agree to terms" to a clinic's privacy officer saying yes. RouteToRecovery, step by step.

STEP 1: The product
Femke Dijkstra built RouteToRecovery, a triage app for a small network of three physiotherapy clinics around Utrecht. Patients described their symptoms in a free-text field, and the app suggested which specialist to book. In demos, it worked beautifully.

STEP 2: What was underneath
Every symptom description sat in the same Supabase table as patients' names and phone numbers. One row-level security policy let any authenticated clinic staff account read every patient's full history. And the descriptions were sent on to a marketing email tool that had never seen a Data Processing Agreement.

STEP 3: Reclassify
The review classed the symptom fields as special-category data and moved them into a separate, encrypted table, with staff-role access limited to the clinic a patient had actually booked with.

STEP 4: Log access
Read-access logging, so any clinic manager could see exactly who had opened a given record.

STEP 5: Real consent
The general "I agree to terms" checkbox was replaced with a specific consent screen naming what the symptom data was used for.

STEP 6: Clean data path
The marketing tool was removed from the data path entirely, replaced by a transactional email provider covered by a proper DPA.

STEP 7: The contract
Four weeks later, RouteToRecovery signed its first clinic contract, after the clinic's own privacy officer reviewed the sub-processor list and access-log capability directly. Launch Ready Package: live in 12 business days, €3,100.

"I thought GDPR meant a cookie banner. I didn't know my symptom field needed its own consent screen until someone showed me what 'special category data' actually meant for my database." - Femke Dijkstra

Which of your free-text fields might be collecting special-category data?

https://launchstudio.eu/en/blog/healthtech-prototypes-patient-data-decisions-before-launch

#HealthTech #GDPR #StartupFounders #DataPrivacy #LaunchStudio #Manifera
