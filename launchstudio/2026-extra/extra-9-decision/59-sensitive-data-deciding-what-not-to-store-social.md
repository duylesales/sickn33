Joris Dekker never decided to store clinical notes in plaintext. He never decided anything about that field at all.

Joris built Spreekuur, a scheduling tool for independent therapists to manage client appointments, using Cursor over several intense weekends. He moved fast, and the schema grew organically as features were added.

Early on, a free-text "session_notes" column appeared. A placeholder for a "maybe someday" feature that never shipped. Cursor had generated it, and nobody revisited whether it should exist.

But a handful of early users found it. And they started typing genuine clinical notes into it.

No encryption. No access restriction beyond standard row-level security. Fully visible to Joris's own debugging queries.

Ahead of a partnership with a therapy practice network, LaunchStudio ran a review. The field was flagged immediately: effectively unmanaged special category health data, in a plaintext column, never part of any deliberate product decision.

The fix had two paths. For users not actively using the field, remove it entirely. For active users, migrate their notes to an application-layer-encrypted column, with access logged and restricted to the individual therapist's own session.

Spreekuur launched the practice-network partnership with a schema Joris could describe field by field. The resolved field became the centrepiece of an honest, specific answer in the network's own security review, instead of a liability he'd have had to disclose reactively.

"I didn't consciously decide to store clinical notes insecurely. I just never consciously decided anything about that field at all - it was just there, from a feature I forgot I'd half-built." - Joris Dekker

Which columns in your database did nobody consciously decide to keep?

https://launchstudio.eu/en/blog/sensitive-data-deciding-what-not-to-store

#IndieHacker #DataMinimisation #LaunchStudio #Manifera #GDPR #AICoding
