Three days after launch, Julia Meijer's hosting bill alert fired.

The amount was several times her expected monthly cost.

Julia, a former veterinary technician in Alkmaar, had built PetPals: an AI-assisted pet-sitting marketplace connecting owners with local sitters. The interface was built mainly with v0, with a connected backend handling bookings and profile photo uploads. She'd just done a modest local launch.

The investigation traced the bill to one thing: a single uploaded file, well over a gigabyte, submitted through the profile photo field. That field had no size restriction at all. The file was processed and stored without any check.

Julia had tested the upload feature maybe a dozen times. Normal phone photos, every time.

LaunchStudio put three things in place across every upload feature in PetPals:
- server-side file size limits,
- file type restrictions,
- per-user upload rate limiting.

Legitimate photo uploads work exactly as before for real users. Upload validation and rate limiting: 5 business days, €1,500.

"I tested that upload feature with normal phone photos maybe a dozen times. It never crossed my mind that nothing was stopping someone from uploading something enormous instead." - Julia Meijer

What's stopping someone from uploading something enormous to your app?

https://launchstudio.eu/en/blog/what-happens-after-you-build-app-with-ai-and-try-to-launch

#AINativeFounder #LaunchStudio #Manifera #AISecure #ProductionReady
