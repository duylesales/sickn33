Two founders? Tick what's true for your company:

☐ Some critical accounts can only be accessed by one of you
☐ Recovery emails for those accounts go to one person only
☐ Some architecture decisions live only in one founder's head
☐ That founder couldn't fully explain the "why" behind all of them today
☐ If one of you were unreachable for a week, small issues would just wait

How many did you tick? Daan Verhoeven and Ilse Kramer of Metricflow decided to find out in one weekend, writing documentation and auditing access across every critical account.

What they found:
✔ Three accounts, the payment processor, the DNS provider and a background-job service, where only Daan had any access at all
✔ No recovery email on those accounts that reached Ilse
✔ Rebuilding access took under two hours once they sat down to do it
✔ The harder part: Daan writing down the reasoning behind architectural decisions he'd made months earlier and had genuinely forgotten himself, until he tried to explain it

Three months later, Daan was unreachable for nine days during a family emergency. A minor billing issue with the payment processor came up in that window, the kind of problem that would previously have waited nine days unresolved.

Ilse resolved it herself in twenty minutes, using the access and documentation from that one weekend.

"I used to think 'key person risk' was a term for companies bigger than us. It turns out a two-person company has the most concentrated version of it there is - and the fix took one weekend, not a hire we couldn't afford." - Ilse Kramer

Which of your accounts would lock up if one founder disappeared for a week?

https://launchstudio.eu/en/blog/when-one-person-understands-your-whole-stack

#SaaS #KeyPersonRisk #LaunchStudio #Manifera #StartupGrowth #FounderLife
