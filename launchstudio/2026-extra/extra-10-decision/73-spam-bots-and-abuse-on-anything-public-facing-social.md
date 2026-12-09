CASE FILE: Four thousand accounts and a €1,900 bill

SUBJECT: Sameninkopen, a group-purchasing tool for hospitality businesses, built in Bolt by Ahmed Bensaid.

EXPOSURE: A free AI feature summarising supplier quotes, available immediately after signup, with no email verification, calling a paid model on every use.

INCIDENT: Nine days after launch, signups jumped from a handful a day to several hundred. Automated traffic called the summariser continuously.

DAMAGE:
- About 4,000 accounts created over one weekend.
- A model bill of about €1,900.
- Discovered on Monday, because the provider's budget alert was set at a monthly threshold that took until then to cross.

SECONDARY DAMAGE: Welcome emails to 4,000 non-existent addresses caused a hard-bounce rate that got his sending domain flagged. For three weeks, real customers' verification emails landed in spam.

REMEDY (abuse prevention and cost controls, delivered in 2 business days):
- Email verification required before any metered feature.
- Signup rate limits by address and by IP.
- A honeypot field on the signup form.
- Per-account and global daily caps on model calls, enforced in the product.
- Disposable domains blocked.
- Alerts on signup rate and daily spend.

VERDICT: The fake accounts were removed, and the sending domain's reputation recovered over about a month.

STATEMENT: "The AI feature was the reason people signed up. It was also a way for anyone in the world to spend my money, and it took nine days for someone to find it." - Ahmed Bensaid

What stops a bot from calling your paid AI feature a thousand times tonight?

https://launchstudio.eu/en/blog/spam-bots-and-abuse-on-anything-public-facing

#SaaS #CyberSecurity #IndieHacker #AICoding #LaunchStudio #Manifera
