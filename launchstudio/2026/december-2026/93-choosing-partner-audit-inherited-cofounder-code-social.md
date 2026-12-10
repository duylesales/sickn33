CASE FILE: Code inherited from a departed co-founder

SUBJECT: Sofia, who became sole owner of a wellness-studio booking platform after her technical co-founder left abruptly.

SITUATION:
- The backend was built with Cursor.
- Her co-founder took with him the only detailed knowledge of how it worked.
- Studios were already using the platform.
- Sofia didn't know whether it was safe to keep running, let alone to grow.

APPROACH: Before any further decision, a full audit by LaunchStudio, with a written, itemised report delivered first.

EVIDENCE:
- Stripe account credentials still tied to the departed co-founder's personal login.
- Row Level Security not enabled on any booking table.
- A third-party calendar API key hardcoded in a public repository.

REMEDY (after Sofia decided to proceed; Relaunch & Scale Package, €3,200, 11 business days):
- Payment credentials migrated to Sofia's own business account.
- RLS policies enabled and tested across all tables.
- The exposed API key rotated and secured.

OUTCOME:
- Sofia regained full, verified ownership of every critical account.
- Three previously unknown security gaps closed before any studio client was affected.

FINDING: When a technical co-founder leaves, the code is only part of what you inherit. The accounts, the credentials and the shortcuts nobody wrote down come too. An audit first, and decisions second, is the order that keeps you in control.

Whose personal login are your production accounts still tied to?

https://launchstudio.eu/en/blog/choosing-partner-audit-inherited-cofounder-code

#LaunchStudio #Manifera #AISaaS #CodeAudit #StartupFounders
