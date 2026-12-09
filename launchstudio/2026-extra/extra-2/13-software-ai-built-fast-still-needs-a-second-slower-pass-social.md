CASE FILE: An API that accepted requests from anywhere

SUBJECT: ClaimClear, an AI-assisted insurance claims tracking SaaS built by Ruben de Groot, a former insurance claims adjuster in Amersfoort, with Bolt. It grew from an internal pilot with one partner insurer to several external partner integrations.

TRIGGER: A partner's own security team evaluated ClaimClear before a formal integration.

EVIDENCE:
- The API accepted cross-origin requests from literally any domain.
- No allow-list in place at all.
- It never caused a visible problem internally: ClaimClear's own frontend always called the API from an already-allowed context.

REMEDY (LaunchStudio, API access control and CORS hardening, 8 business days, €2,300):
- A proper origin allow-list restricting API access to ClaimClear's known frontend and verified partner domains.
- Zero disruption to ClaimClear's own internal usage.

VERDICT: Exposure closed before the partner integration proceeded.

STATEMENT: "Nothing about our own usage of the API ever looked wrong, because of course it wouldn't - we were always calling it from the one place that was always going to be allowed either way." - Ruben de Groot

Which domains is your API willing to answer?

https://launchstudio.eu/en/blog/software-ai-built-fast-still-needs-a-second-slower-pass

#SaaSFounder #LaunchStudio #Manifera #AISecure #API
