A letter to the non-developer editing their app in Cursor

Dear founder,

Eight good changes can make you trust the ninth. Set up a safety net first.

Hanneke Voskuil built Pensionplanner with Lovable, boarding kennel management for her own kennel and six others around Barneveld and Ede. She moved to Cursor to change how availability was displayed.

How it went:
- changes one to eight went well: wording, a date format, an extra intake field,
- change nine fixed a permissions error, and silently removed the check restricting bookings to the owning kennel,
- for nineteen days, every kennel could see every other kennel's bookings, including customer names, addresses and some animals' medical notes,
- change twelve stopped the app starting on a Saturday morning; with no version control, local environment or staging, it was down for four hours while she undid edits from memory.

Six business days of work:
- version control, with a history started,
- a local environment with anonymised data, plus staging,
- the access check restored and the access model rewritten per table and per operation, tested from two kennel accounts,
- logging and error tracking, because the nineteen-day exposure couldn't be assessed without logs, and the six kennels were told exactly that,
- project rules naming access, authentication and invoicing as files the assistant mustn't modify,
- a short guide to which changes Hanneke can safely make herself.

She still makes her own wording and layout changes, now on a branch with a staging check first. The kennels stayed. €3,500.

"Eight changes went perfectly, so I trusted the ninth. It fixed the error by deleting the rule that kept six kennels' customers apart, and I had no way to tell that was what had happened." - Hanneke Voskuil

Branch first, check on staging,
The LaunchStudio team

P.S. If your AI assistant removed an access check today, how would you find out?

https://launchstudio.eu/en/blog/cursor-for-non-developers-what-it-can-and-cannot-do

#Cursor #NoCode #DataProtection #AICoding #LaunchStudio #Manifera
