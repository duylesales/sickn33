CASE FILE: The launch day CORS error

SUBJECT: Plantwijzer, built by Mila Verbeek with Bolt and Supabase. A subscription service: customers photograph a houseplant, get an AI diagnosis of its health and receive care reminders.

INCIDENT: It worked perfectly on the Bolt preview domain. On launch day, Mila connected plantwijzer.nl and announced it to her 9,000 newsletter subscribers. Every diagnosis failed with "blocked by CORS policy". An online suggestion to allow all origins fixed some requests, not others.

EVIDENCE: Four overlapping issues.
- The diagnosis function's allowed origin was hard-coded to the preview domain.
- The function didn't handle OPTIONS requests at all, so it only worked for simple requests.
- Oversized images crashed the function, which returned a 500 without headers. That looked like the same CORS error.
- The care-reminder screen called the AI provider's API straight from the browser, with the API key visible in the frontend bundle.

REMEDY (LaunchStudio, 3 business days, €1,400):
- A shared CORS helper with an allowed-origins list for production, staging and local development, covering both plantwijzer.nl and www.plantwijzer.nl.
- Every function answers preflight requests and returns headers on errors.
- Image size validated before upload, with a clear message for oversized photos.
- The AI call moved into an edge function, and the exposed key rotated.
- Function errors sent to error monitoring.

VERDICT: Diagnoses worked again the same evening. In the first week, around 1,100 customers ran diagnoses with no CORS errors, and the rotated key closed a gap that could have run up AI costs on Mila's account.

STATEMENT: "I spent four hours fighting a CORS message. The real problems were a hard-coded domain, a crash and a key I didn't know was public." - Mila Verbeek

Is your CORS error really a CORS error?

https://launchstudio.eu/en/blog/why-do-i-get-cors-errors-in-my-ai-built-app

#CORS #Bolt #Supabase #WebDevelopment #AIFounder #LaunchStudio #Manifera
