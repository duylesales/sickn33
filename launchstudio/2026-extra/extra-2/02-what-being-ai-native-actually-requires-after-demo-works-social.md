Myths about multi-tenant apps, from a contract tool for law firms.

Sophie Dekker, a former paralegal in Utrecht, built ClauseCheck with Bolt: an AI tool that flags risky clauses in client contracts for small law firms. Several firms were onboarded as separate accounts within the same application.

MYTH: Separate accounts means separate data.
FACT: A second firm's admin, testing out of curiosity, changed a document ID in the URL of a contract review page and found herself looking at a different firm's uploaded client contract, sensitive names and deal terms included.

MYTH: If a user is logged in, the request is safe.
FACT: LaunchStudio's review confirmed the document-fetch endpoint checked only whether a user was logged in, not whether the document belonged to that user's firm.

MYTH: Fixing this means fixing it account by account.
FACT: LaunchStudio added explicit ownership verification to every document query. A request outside the requesting firm's own scope is now rejected server-side, across every existing and future account. Multi-tenant isolation audit and remediation: 8 business days, €2,200.

"The idea that changing a number in the URL could show someone another firm's actual client contract still makes me a little sick. I assumed accounts were just separate." - Sophie Dekker

What happens in your app when someone changes an ID in the URL?

https://launchstudio.eu/en/blog/what-being-ai-native-actually-requires-after-demo-works

#IndieHacker #LaunchStudio #Manifera #AISecure #SaaS
