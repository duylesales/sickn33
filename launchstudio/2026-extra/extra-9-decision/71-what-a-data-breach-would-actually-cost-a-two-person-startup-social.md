The bucket that was public for nine days (dramatized, real facts)

REVIEWER: Your storage bucket for uploaded client invoices. It's set to public read.
BRAM: Since when?
REVIEWER: Since it was created. Nine days ago. A Bolt-generated default nobody reviewed.
BRAM: What's in it?
REVIEWER: PDFs. Names, IBANs, VAT numbers. Roughly 1,100 end customers of your bookkeeper users.

Bram Voskuijlen and his co-founder run Ledgerlytics, an invoice-reconciliation SaaS for freelance bookkeepers, built on Bolt and hosted on Supabase and Vercel. He'd commissioned the review after reading about a competitor's breach.

BRAM: Any sign someone accessed it?
REVIEWER: No evidence in the access logs.
BRAM: So we're fine.
REVIEWER: "No evidence" isn't "no risk". Under GDPR, the duty to assess and possibly notify is triggered by the exposure itself, not proof of harm.
BRAM: Then we confirm the logs are complete, and we notify.

A forensic review confirmed the logs were complete. A precautionary notification went to the Autoriteit Persoonsgegevens within the 72-hour window, plus direct notices to the few end users whose full IBAN was visible.

The regulator closed the matter with a written acknowledgment and no further action, citing the prompt notification and remediation. Ledgerlytics lost zero paying customers. But the review, the notification process and two days of paused product work cost roughly €4,800 in direct spend and founder time.

"I'd read the €4 million headline number a dozen times and it never made me do anything. Getting an actual bill for €4,800 for something that could have been a lot worse - that's what got the storage permissions audit into our monthly routine." - Bram Voskuijlen

When did you last check which of your storage buckets are public?

https://launchstudio.eu/en/blog/what-a-data-breach-would-actually-cost-a-two-person-startup

#SaaS #GDPR #LaunchStudio #Manifera #DataSecurity #StartupGrowth
