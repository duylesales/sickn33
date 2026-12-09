An open letter to every founder whose app runs on shared devices

Dear founder,

When a student clicks "log out" on a shared classroom computer, is the session really over?

Anna Visser, a former secondary school teacher in Kampen, built ToetsTijd with Cursor: an AI-assisted e-learning quiz platform used across several schools, on shared classroom computers where students log in and out throughout the day.

An IT-savvy teacher tested it out of professional caution. She saved a session token before logging out, then resent it manually afterward. It still granted full access, even though the interface showed a logged-out state.

LaunchStudio's review confirmed it. Logout only cleared the token from the frontend's local storage. On the server, the token was never invalidated.

The fix: proper server-side session invalidation on logout, confirmed by checking that a captured pre-logout token stops working immediately. That matters especially for ToetsTijd's shared-device classrooms. Server-side session invalidation implementation: 5 business days, €1,600.

"The interface looked completely logged out every single time I tested it myself, which is exactly why I never suspected anything was actually still active underneath. It took a teacher specifically testing for this shared-device scenario to catch it." - Anna Visser

Logged out should mean logged out,
The LaunchStudio team

P.S. Have you ever reused a token after logging out of your own app?

https://launchstudio.eu/en/blog/your-ai-software-app-passed-every-demo-has-it-passed-a-real-audit

#IndieHacker #LaunchStudio #Manifera #AISecure #Authentication
