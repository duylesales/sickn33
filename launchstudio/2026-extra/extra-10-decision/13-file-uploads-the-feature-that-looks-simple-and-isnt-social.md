CASE FILE: The portfolio upload that became a public file server

SUBJECT: Craftlink, a marketplace connecting freelance artisans with local clients, built in Lovable by Nadia Kowalski. Artisans upload photos of past work to a portfolio.

DESIGN: The portfolio bucket was set to public read by default. Fine for photos.

THE REUSE: The same upload component was reused, unmodified, for a "verification document" step where artisans uploaded ID for account approval.

EVIDENCE: A routine review found:
- ID documents landed in the same public bucket as portfolio photos.
- At predictable, sequentially generated URLs.
- Anyone who could guess or enumerate the URL pattern could view another artisan's ID.
- No login, no authorisation check, no log of who accessed what.
- Nothing had been actively exploited before it was caught.

REMEDY (Launch Ready engagement, upload and storage hardening, delivered in 5 business days):
- The two upload flows split onto separate storage paths.
- Verification documents moved to a private bucket, with signed URLs scoped to admin review only.
- Magic byte validation, rejecting the handful of malformed uploads already in the bucket.
- Expiring, single-use signed URLs for the admin review interface.

VERDICT: Verification documents are no longer publicly reachable under any URL. The portfolio upload, genuinely fine to keep public, was left untouched, so artisans' work displays exactly as before.

STATEMENT: "It hadn't occurred to me that 'reuse the upload component' meant reusing its public bucket too. That's the kind of gap you don't see until someone who isn't you looks at it." - Nadia Kowalski

Which upload components in your app were reused for something more sensitive?

https://launchstudio.eu/en/blog/file-uploads-the-feature-that-looks-simple-and-isnt

#IndieHacker #AICoding #ProductionReady #SaaS #LaunchStudio #Manifera
