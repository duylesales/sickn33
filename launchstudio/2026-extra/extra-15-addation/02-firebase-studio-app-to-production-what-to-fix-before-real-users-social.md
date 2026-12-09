🔥 Three myths about Firebase Studio apps, tested on a food bank rota

MYTH: "If users have to sign in, my data is protected."
FACT: Inzetrooster's rules were still the prototype's if request.auth != null. Every signed-in volunteer could read every other volunteer's phone number and address.

MYTH: "Where the database lives is a detail."
FACT: The Firestore database had been created in a US multi-region. For an app holding volunteers' addresses, that was a decision nobody had actually made.

MYTH: "A tiny AI feature can't cost much."
FACT: The feature that drafted shift reminders was callable without limits.

The app belongs to Ingrid Hoekstra, who coordinates volunteers for food banks around Leeuwarden. In three weekends, Firebase Studio built her a clean Next.js interface with Google sign-in and Firestore. Two weeks into a pilot with four locations, a volunteer who worked in IT warned her about the open data. All testing was also happening on the live database.

What LaunchStudio changed in 8 business days (€2,450):
• A new production project with Firestore in europe-west4, pilot data migrated
• Rules limiting volunteers to their own profile and their location's schedule, coordinators scoped by a custom claim
• App Check enforced, reminders behind an authenticated function with a daily quota, budget alerts on
• The old project became staging, with deploys through the Firebase CLI from GitHub

Today: eleven locations, around 380 volunteers, Firebase costs below €25 a month. Ingrid still builds in Firebase Studio, on staging first.

"Firebase Studio gave me the app. LaunchStudio gave me the confidence to put real people's addresses in it." - Ingrid Hoekstra

Which myth did your app believe?

https://launchstudio.eu/en/blog/firebase-studio-app-to-production-what-to-fix-before-real-users

#FirebaseStudio #Firebase #GDPR #NonProfit #AIFounder #LaunchStudio #Manifera
