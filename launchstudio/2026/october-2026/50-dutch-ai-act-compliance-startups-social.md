Myths about the EU AI Act, tested against Lars's €500k deal.

Lars founded a fast-growing HR tech startup in Amsterdam. His SaaS used a custom LLM to read hundreds of applicant resumes and rank the top 10 candidates for a job. He was about to close a €500k contract with a major Dutch multinational.

MYTH: The AI Act is a problem for big AI companies, not startups.
FACT: In technical due diligence, the multinational's legal team classified Lars's software as a "High-Risk AI System" under the EU AI Act, and asked for his algorithmic audit trails.

MYTH: If the AI's answers are good, you don't need records.
FACT: The app just sent resumes to Anthropic's API and printed the response. Zero prompt logs, no record of why one candidate ranked above another, no human-in-the-loop safeguards. The multinational paused the deal indefinitely.

MYTH: Compliance is paperwork.
FACT: It was architecture. Over the next month, LaunchStudio's enterprise architects rebuilt the backend:
- an immutable, append-only logging system in PostgreSQL recording the exact prompt, the specific resume text and the AI's reasoning for every candidate,
- a "Circuit Breaker" UI, where the AI only suggests rankings and a human HR manager must log in, review the reasoning and click "Confirm" before anything is final,
- that confirmation logged as part of the audit trail.
€18,500 for compliance architecture, immutable logging and HITL implementation, completed in 35 business days.

MYTH: Regulation only slows you down.
FACT: Lars passed the multinational's legal and technical audit, won the €500k contract, and certified his software as EU AI Act compliant, a major advantage over other European HR startups.

"LaunchStudio didn't just fix my code; they saved my company from regulatory extinction." - Lars

Could you show an auditor why your AI ranked one person above another?

https://launchstudio.eu/en/blog/dutch-ai-act-compliance-startups

#LaunchStudio #Manifera #AISaaS #SurvivingEUAIActComp #TechFounders
