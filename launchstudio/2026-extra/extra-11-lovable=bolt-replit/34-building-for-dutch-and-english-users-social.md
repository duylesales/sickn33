CASE FILE: Dutch everywhere except where it mattered

SUBJECT: Praktijkplanner, an appointment tool for independent physiotherapists and dietitians, built in Lovable by Lotte Verhoeven. About sixty practices across Noord-Brabant. The interface had been translated into Dutch by a colleague.

SYMPTOMS:
- Patients arriving on the wrong day.
- An accountant returning an invoice.
- Practice owners saying the tool "felt foreign", without knowing why.

EVIDENCE: The cause was formats, not translation.
- Dates in American order: 03/04 read as 3 April by patients, generated as 4 March by the system.
- Prices with a decimal point instead of a comma.
- Calendar weeks starting on Sunday.
- Confirmation emails always in English, because language lived only in the browser.
- Invoices in English terminology, which the accountant objected to.

REMEDY (completed in 7 business days, €3,250):
- Strings extracted into a proper structure.
- Dates, times, numbers and currency made locale-aware.
- Calendar weeks starting on Monday.
- A language preference stored per practice and per patient, applied to every outgoing message.
- Invoices rebuilt in Dutch with correct terminology.
- Dutch marketing pages given their own addresses, with alternate-language annotations.

VERDICT: Wrong-day arrivals reported by practices dropped to near zero over the next two months. Two practices evaluating a competitor stayed.

STATEMENT: "Everything was translated. It still felt like a foreign product, and it turned out the reason was that we were showing Dutch physiotherapists American dates." - Lotte Verhoeven

Are your dates, prices and calendar weeks Dutch, or only your words?

https://launchstudio.eu/en/blog/building-for-dutch-and-english-users

#i18n #Localization #DutchMarket #WebApps #LaunchStudio #Manifera
