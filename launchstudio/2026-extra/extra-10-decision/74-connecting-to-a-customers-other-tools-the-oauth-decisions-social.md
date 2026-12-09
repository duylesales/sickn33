The connection page said "Connected" for eleven practices. The sync had been broken since March.

Nienke Bakker runs Afsprakenlijn, an appointment-coordination tool for physiotherapy practices, built in Cursor. It synchronises appointments into practitioners' Google Calendars.

In June, a practice reported double-bookings.

Their sync had stopped in March. The practice manager who first authorised the connection had changed her Google password. The token refresh failed. The error was logged. And nothing else happened. No flag in the product. No email. The connection page still said "Connected".

Eleven practices were in the same state. Three of them for over two months.

The review found two more issues. Refresh tokens were stored unencrypted, so a copy of the database would have granted calendar access for 40 practices. And the integration had requested full read-write access across all calendars, when a narrower scope covering only events the app itself created would have been enough. That broader request had also pushed the app into a stricter verification tier.

The fix: tokens encrypted at rest, with a key held outside the database. Centralised refresh handling, protected against concurrent refreshes. Connection health shown in the product, with email alerts on failure and one-click reconnect. And narrower scopes at the next re-authorisation, which removed the stricter verification requirement. Integration hardening and connection monitoring: 3 business days.

"Eleven practices thought their calendars were syncing. The product said Connected on every one of them, and it had been wrong since March." - Nienke Bakker

What does your integration show when a token refresh fails?

https://launchstudio.eu/en/blog/connecting-to-a-customers-other-tools-the-oauth-decisions

#OAuth #SaaS #API #IndieHacker #LaunchStudio #Manifera
