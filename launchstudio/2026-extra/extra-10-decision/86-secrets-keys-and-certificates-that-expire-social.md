The certificate expired on a Saturday. The audit found something worse. Wachtkamer, stage by stage.

STAGE 1: The setup
Youssef Hamdi runs Wachtkamer, a check-in system for medical practices, built in Cursor. Certificate renewal was automated and had worked reliably for over a year.

STAGE 2: The change
Adding a subdomain, a DNS change removed a record the renewal process relied on.

STAGE 3: The silent failures
Renewal failed silently at 60 days, and again at 75.

STAGE 4: Saturday morning
The certificate expired. Every browser showed a full-page security warning. Practices open on Saturday couldn't check patients in. The first message reached him two hours later. The fix took another hour once identified.

STAGE 5: The audit
- The payment provider's secret key in the repository history, committed 14 months earlier in a config file deleted three days later, never rotated.
- A storage access key with full read and write permissions in the frontend bundle, used for uploads.
- An OAuth client secret for the practice-management integration, 22 months old on a two-year expiry, due to fail within eight weeks.

STAGE 6: The fix
All credentials rotated. An inventory of where each is used and when it expires. Reminders and monitoring for certificate expiry at 14 days. Uploads reworked to use short-lived server-issued credentials instead of an embedded key. Secret scanning enabled on the repository. Credential audit, rotation and expiry monitoring: 2 business days.

"The certificate was the visible problem. The audit it triggered found a payment key that had been sitting in my repository for over a year, which was the actual one." - Youssef Hamdi

Do you have a list of every secret in your product and when each one expires?

https://launchstudio.eu/en/blog/secrets-keys-and-certificates-that-expire

#SaaS #IndieHacker #DevOps #CyberSecurity #LaunchStudio #Manifera
