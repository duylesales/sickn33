Picture a member walking into a fitness studio.

She taps the shared tablet at reception and logs in to check in. For several seconds, the screen shows someone else's name, membership type and upcoming bookings: the previous member's. Once, tapping quickly, she booked a class on that other member's account. On her own phone, the class list sometimes showed another member's bookings marked as hers.

That complaint reached Daan Peters. He built Ledenloket with Lovable and Supabase, a check-in and account app for fitness studios: members log in on a tablet at the entrance to check in, view their membership and book classes, and use the app on their own phones too. Nine studios used it, each with a shared tablet at reception.

His database was locked down properly. The leak was everywhere else. Logout only called Supabase's sign-out. React Query kept every result under keys without a user ID. The profile and selected studio sat in local storage. A global store held the member ID used for bookings until the new profile loaded. And a Cloudflare rule cached the "today's classes" API route, personalised "booked" flag included.

LaunchStudio fixed it in 4 business days, for €1,700. CDN caching was removed for authenticated routes, with private, no-store headers on all personalised responses. A central logout routine now clears the query cache, resets every store, removes local storage keys, closes realtime channels and reloads the app. Query keys include the member ID, and bookings take the member ID from the server session, not client state. Kiosk tablets log members out automatically after 60 seconds of inactivity. With LaunchStudio's help, Daan assessed the incident, documented it as a data breach under the GDPR and informed the affected members.

Now, when the next member walks in, the tablet shows nothing of the last one. Shared-device tests across all key screens confirm it, no further complaints came in, and studios now mention the automatic kiosk logout when recommending Ledenloket.

"My database was locked down properly. The leak was in everything my app remembered after people left." - Daan Peters

What does your app remember after a user logs out?

https://launchstudio.eu/en/blog/why-does-my-app-show-another-users-data-after-logout

#Privacy #SessionSecurity #GDPR #FitnessTech #AIFounder #LaunchStudio #Manifera
