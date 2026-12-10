A login page that looked right, and the gap behind it. FitVolg, phase by phase.

PHASE 1: The request
Fenna Kuipers, a personal trainer with a small studio in Sittard, built FitVolg in Lovable: workout programmes and progress tracking for her clients. She asked Lovable to add a login so each client could see only their own plans.

PHASE 2: It looked correct
The login and signup pages looked right and worked smoothly in her own testing.

PHASE 3: The accidental test
Before rollout, her brother, a software engineer, tried it out of curiosity. The workout-plan pages still fetched data by a simple URL parameter, with no server-side check that the logged-in user owned that plan. Any client, once logged in, could open any other client's workout history and personal notes by changing a number in the address bar.

PHASE 4: The decision
Rather than risk that reaching real clients, Fenna brought in LaunchStudio to implement authentication properly.

PHASE 5: The fix
- FitVolg migrated to Supabase Auth with proper Row Level Security.
- Every existing page and query audited for correct user scoping.
- Automated tests checking cross-user data access before each deployment.
€1,700 with the Launch Ready Package for authentication hardening, completed in 7 business days.

PHASE 6: Launch
FitVolg launched to her 24 personal-training clients with verified, tested data isolation. Had the gap reached them, it would have exposed sensitive fitness and health notes between people who often knew each other within her studio.

"My brother found it by accident, testing out of curiosity. If a client had found it first, it would have been a disaster - some of my clients know each other. LaunchStudio didn't just add a login page, they verified it actually protected people." - Fenna Kuipers, FitVolg

Does your login protect the data, or just the front door?

https://launchstudio.eu/en/blog/add-authentication-lovable-app-without-breaking

#Authentication #LaunchStudio #Manifera #AINativeFounder #Cybersecurity #SaaS
