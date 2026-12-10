Referral letters at a guessable address vs signed, five-minute links. Verwijzing, before and after.

Nadia el Amrani built Verwijzing on Replit, a referral-handling tool for a general practice and two allied-health clinics in Roosendaal. Doctors upload referral letters as PDFs; the receiving clinic downloads them. The upload feature came from one session and worked for seven months.

BEFORE ➜ AFTER

Files written into the project directory, so four older referrals vanished after a redeploy ➜ All files in a private bucket under random identifiers, with ownership recorded per clinic
Served from a public path ➜ Public serving removed entirely
Named from the patient's surname and a sequence number; a practice manager changed the number and saw another patient's letter ➜ Downloads through signed links valid for five minutes, after an authorisation check, tested from a second account
No upload checks ➜ Server-side size limits and content-based type validation, plus per-account rate limiting
No record of who retrieved what ➜ Access logging
No retention rules ➜ A written retention policy, with erasure implemented across storage and backups

The exposure was treated as a health-data breach: feature offline that afternoon, logs examined, and the practice's data protection officer involved in assessing notification. The logs showed only the practice manager who reported it had accessed the pattern. The four lost files were re-requested, and the clinics stayed. €3,400, completed in 6 business days.

"Somebody changed a number in a web address and saw another patient's referral letter. Nothing had gone wrong technically. That was exactly how I had built it." - Nadia el Amrani

What happens if someone changes the number at the end of one of your file links?

https://launchstudio.eu/en/blog/replit-file-uploads-where-user-files-should-live

#Replit #DataProtection #AVG #HealthTech #LaunchStudio #Manifera
