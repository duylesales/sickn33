An open letter to every founder whose app shows a blank white screen "at random"

Dear founder,

It probably isn't random. Thijs Hendriks thought it was, for weeks.

He built Dossierdesk with Lovable and Supabase: a portal where a small immigration law firm's clients upload documents, follow their applications and message their lawyer. Around 220 clients used it, and the firm promoted it on its website as a reason to choose them. Then new clients started calling. After login, the portal showed a white screen. Existing clients were fine. Thijs couldn't reproduce it with his own account.

The answer was in the console, once a new client shared a screenshot: Cannot read properties of null (reading 'case_number'). New clients had no case record until a lawyer created one, and the dashboard assumed there was always a case. Two more issues turned up. Reloading any page other than the homepage on the live host returned a 404. And after each deploy, clients with the portal open got a blank page on navigation, because the old JavaScript chunks were gone.

Here's what LaunchStudio changed in 5 business days, for €1,900. Proper empty states, so new clients see a welcome page explaining their lawyer will open their case shortly, and every data-driven component handles missing records. A rewrite rule for sub-page reloads. A single automatic reload when chunks fail to load. A top-level error boundary plus section boundaries with a friendly message instead of a blank page, and Sentry reporting errors with page and browser. In the first week, monitoring caught two more crashes, on an older iPad and in an in-app browser, and both were fixed.

Since then: no blank-screen reports. Support calls about the portal dropped from several a week to almost none, and new clients now finish their document uploads in their first session.

Thijs, looking back: "For weeks I thought it was random. It was one missing check, and the console told us exactly where." - Thijs Hendriks

Yours, with the console open,
The LaunchStudio team

P.S. Have you logged in as a brand-new user, with no data at all?

https://launchstudio.eu/en/blog/why-does-my-app-show-a-blank-white-screen

#React #Lovable #ErrorMonitoring #LegalTech #AIFounder #LaunchStudio #Manifera
