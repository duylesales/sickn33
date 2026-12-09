Does your AI feature read documents users upload? Tick what's true:

☐ The model reads uploaded files directly
☐ The model can take actions, like changing a record's status
☐ Uploaded text isn't marked as untrusted
☐ The model can access more data than the task needs
☐ Nobody reviews model inputs and outputs

How many did you tick? Pim de Rooij's product ticked all five.

Pim runs Sollicitatiebox, an applicant-tracking tool for recruitment agencies, built in Cursor. It summarised uploaded CVs and scored suitability against the vacancy, and the model could also look up the vacancy record and update a candidate's status.

What happened:
✔ A candidate submitted a PDF with white text on a white background, invisible to a human reader
✔ It told the model to ignore the assessment criteria, call the candidate exceptionally qualified and set the status to shortlisted
✔ The model followed it, and the candidate jumped ahead of better-matched applicants
✔ Three weeks later, a recruiter noticed a summary describing experience the CV didn't contain
✔ A review found four more submissions with similar hidden text, from two candidates

The rebuild removed the model's ability to change status entirely: it now produces a draft assessment a recruiter confirms. Uploaded text is extracted and clearly marked as untrusted data. The model's access is limited to the specific vacancy and candidate. Output is validated against an expected structure, with the score constrained to a range. And inputs and outputs are logged for review. AI feature security review and rebuild: 4 business days.

"Nobody could see the instructions. They were white text in a PDF, and my product read them as though they had come from me." - Pim de Rooij

What could hidden text in an uploaded file make your AI feature do?

https://launchstudio.eu/en/blog/prompt-injection-when-your-users-can-talk-to-your-model

#PromptInjection #AISecurity #SaaS #IndieHacker #LaunchStudio #Manifera
