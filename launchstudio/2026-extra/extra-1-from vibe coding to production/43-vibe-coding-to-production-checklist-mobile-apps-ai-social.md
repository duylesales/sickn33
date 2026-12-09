An App Store rejection that was really a security finding (dramatized, real facts)

MELISSA: Apple rejected HerstelApp. They flagged inadequate data protection disclosure for the photo data.
ENGINEER: What does the app store?
MELISSA: Patients track home rehabilitation exercises and log progress photos. The photos are cached on the device for offline access.
ENGINEER: Cached how?
MELISSA: My testing confirmed they save and load correctly every time.
ENGINEER: That's whether they work. Let's look at how they're stored.
MELISSA: And?
ENGINEER: Plain, unencrypted local storage. It functions, but if a patient's phone is lost, stolen or used by someone else, those photos are exposed.
MELISSA: So the rejection wasn't just paperwork.
ENGINEER: It surfaced a genuine gap. We fix both: device-level encryption for cached patient data, and a disclosure that accurately describes the corrected storage.

Melissa Kortekaas, a former physical therapist in Nieuw-Vennep, built HerstelApp as a React Native app generated with Cursor. After LaunchStudio's mobile-specific hardening (data encryption and review compliance, live in 10 business days, €2,600), HerstelApp passed App Store review on resubmission. The patient photos are now actually protected on-device, not just superficially compliant.

"My testing confirmed the photos saved and loaded correctly every time. It never occurred to me to check how they were actually stored on the device itself - Apple's review was, honestly, the first time anyone looked at that specific question, and it turned out the answer wasn't good enough." - Melissa Kortekaas

Do you know how your mobile app stores sensitive data on the device?

https://launchstudio.eu/en/blog/vibe-coding-to-production-checklist-mobile-apps-ai

#IndieHacker #LaunchStudio #Manifera #VibeCoding #MobileApp
