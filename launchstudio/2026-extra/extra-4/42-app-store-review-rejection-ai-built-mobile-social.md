Rejected by the App Store over one missing screen. HuisdierZorg, before and after.

Lynn Verheul, a founder in Sittard, built HuisdierZorg with Cursor and a React Native wrapper: a pet care mobile app with pet profiles, vet appointment reminders and medication tracking. It looked complete and worked smoothly in testing, so she expected a routine approval. Within days, the rejection came back citing Guideline 5.1.1(v): users could create an account, but couldn't delete it from inside the app.

BEFORE ➜ AFTER

Prompts covering signup, login and password reset, but nobody ever typed "account deletion" ➜ A self-service deletion flow reachable from account settings
No deletion code anywhere in the generated codebase ➜ Deletion that actually purges pet profiles and appointment history from the database
"Deleted" could have meant just flagged inactive ➜ Real data removal, not a status change
Sign in with Apple tokens left untouched ➜ Associated Sign in with Apple tokens revoked in the same action
App Store rejection ➜ Passed review on resubmission, with no further compliance flags

Compliant account deletion flow, data purge logic and Sign in with Apple token revocation: 4 business days, €650.

"I didn't even know account deletion was a requirement until Apple told me. It felt like such an obvious oversight in hindsight - but Cursor never once suggested it because I never asked." - Lynn Verheul

Which store requirement would your AI tool never build unless you asked for it?

https://launchstudio.eu/en/blog/app-store-review-rejection-ai-built-mobile

#AINativeFounder #LaunchStudio #Manifera #AppStoreReady #MobileApp
