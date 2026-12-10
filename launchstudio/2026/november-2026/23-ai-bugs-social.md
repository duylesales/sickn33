CASE FILE: The regulation that didn't exist

SUBJECT: Kevin de Boer, a compliance officer in Amsterdam. Built ComplianceCheck in Cursor: fintech startups upload marketing copy, and the AI flags statements that break Dutch AFM financial markets rules.

INCIDENT: Two weeks into a beta with three local fintechs, a furious email. The AI had flagged a legitimate sentence and cited "AFM Directive 2025/14 on Retail Investment". The user's legal team spent three hours looking for it before realising it didn't exist. The AI had invented a highly specific, plausible-sounding law.

FAILED FIX: Kevin added "DO NOT MAKE UP LAWS" to the system prompt. The hallucinations kept coming, intermittently.

DIAGNOSIS: In a deep-dive session, LaunchStudio explained that prompting alone can't solve hallucination. It needs architectural constraints.

REMEDY (14 business days, €5,500, Launch & Grow Package with AI Pipeline Hardening):
- A robust RAG pipeline connected to a verified database of actual AFM and EU regulations.
- A Validator Pipeline: before any feedback reaches the user, a second, faster LLM checks each flagged issue against the retrieved documents.
- Any claim the validator can't find in the source text is silently dropped.

OUTCOME:
- The hallucinations stopped completely, and accuracy rose sharply.
- Kevin sold the software to a mid-sized accounting firm in Rotterdam.
- ComplianceCheck now generates €3,200 MRR.

STATEMENT: "I thought fixing an AI bug meant writing a better prompt. LaunchStudio taught me that fixing an AI bug means building a better architecture. They gave me a system that actually catches the AI when it lies." - Kevin de Boer

What in your product catches the AI when it makes something up?

https://launchstudio.eu/en/blog/ai-bugs

#AIBugs #SoftwareEngineering #TechFounders #PromptInjection #LLM #LaunchStudio
