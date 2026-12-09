FitPlanner and the logout that didn't end anything, stage by stage.

STAGE ONE: The setup
Sven Kuipers, a former personal trainer in Amersfoort, built FitPlanner with Lovable: an AI tool that generates personalised workout programmes from client fitness assessments. Partner gyms used it on shared front-desk tablets, with trainers logging in and out all day to check different clients' programmes.

STAGE TWO: The observation
A trainer at one partner gym noticed a colleague still seemed to have access to client data on the shared tablet, even after logging out and another trainer logging in.

STAGE THREE: The investigation
Sven brought FitPlanner to LaunchStudio. The review confirmed the mechanism. Logout cleared the token from the tablet's browser storage, but on the server the token stayed valid indefinitely. No expiration. No server-side invalidation on logout. Any device that had ever captured the token, including via browser history or caching on a shared tablet, could in principle keep using it.

STAGE FOUR: The fix
Server-side session invalidation on logout, plus a reasonable token expiration window. 4 business days, €1,250.

STAGE FIVE: Shared tablets, safely
Especially important for FitPlanner, where several trainers share devices across multiple partner gyms.

"Logout looked completely normal every single time - the screen changed, it asked for a password again. I had no idea that had nothing to do with whether the actual session was dead on the server side. On shared gym tablets, that gap was a real problem waiting to happen." - Sven Kuipers

When a user logs out of your app, does the session actually die on the server?

https://launchstudio.eu/en/blog/session-expiration-token-handling-silent-gap-ai-auth

#AISecure #LaunchStudio #Manifera #VibeCoding #IndieHacker
