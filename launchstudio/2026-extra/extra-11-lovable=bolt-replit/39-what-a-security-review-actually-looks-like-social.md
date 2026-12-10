Fourteen findings sounds like a disaster. For Anne-Fleur Sluiter, three of them mattered.

Anne-Fleur's Bewaarplan had been live for five months: a document-retention tool for eleven small accountancy practices around Apeldoorn, holding client financial documents. Before renewing, one practice's IT adviser asked for evidence of a security review.

The review took three days.

Three findings were serious. The storage bucket for client documents was public, with predictable file names, so anyone who guessed an address could retrieve any document. A staff role field was writable by the account holder, so any user could grant themselves admin access. And document access wasn't logged, so "who opened this client file?" had no answer.

Six were moderate. No rate limiting. Long-lived sessions that survived password changes. Unvalidated uploads. No monitoring. Backups never restored. Outdated dependency versions.

Five were minor, or didn't apply. The report said so, plainly.

Remediation took eight business days, in order of impact. Each fix was verified by reproducing the original finding and confirming it now failed. The report and the remediation record were handed over together. Review plus remediation of eleven findings, with verification and documentation: €4,100, completed in 11 business days.

The practice renewed. Since then, Anne-Fleur has sent the same document to two prospective customers before they asked, and says it shortened both conversations considerably.

"Fourteen findings sounds like a disaster. Three of them mattered, and the report told me which three, which is the entire reason it was worth paying for." - Anne-Fleur Sluiter

Could you hand a prospect a security review today, before they ask?

https://launchstudio.eu/en/blog/what-a-security-review-actually-looks-like

#Cybersecurity #SecurityAudit #Compliance #EnterpriseSaaS #LaunchStudio #Manifera
