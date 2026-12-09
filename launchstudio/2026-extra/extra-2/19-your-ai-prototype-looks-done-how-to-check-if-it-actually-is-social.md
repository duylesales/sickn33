SchenkPunt's exposed Stripe key, by the numbers.

One donation platform
Wouter Smeets, a former nonprofit program coordinator in Dordrecht, built SchenkPunt with v0: an AI-assisted platform helping small nonprofits collect and track recurring donations, integrated with Stripe.

One volunteer developer
Helping another nonprofit evaluate SchenkPunt as a vendor, they opened the browser's developer tools out of habit.

One secret key
Stripe's secret key, sitting directly in the bundled frontend JavaScript, readable by anyone who did the same.

The entire checkout integration
LaunchStudio's review confirmed the secret key had been used in place of the publishable key throughout.

Zero visible symptoms
Donations processed successfully the whole time.

Three fixes
The exposed Stripe key rotated immediately. Publishable and secret key usage correctly separated across frontend and backend. The rest of the integration audited for similar mistakes.

Zero disruption
To the donation flow nonprofits were already using.

5 business days, €1,400
Stripe key audit and secure integration remediation.

"Donations were processing successfully the entire time, so nothing about using the app ever suggested anything was wrong. It took a volunteer with a developer background poking around out of habit to find it." - Wouter Smeets

Which Stripe key is in your frontend code?

https://launchstudio.eu/en/blog/your-ai-prototype-looks-done-how-to-check-if-it-actually-is

#AINativeFounder #LaunchStudio #Manifera #AISecure #Payments
