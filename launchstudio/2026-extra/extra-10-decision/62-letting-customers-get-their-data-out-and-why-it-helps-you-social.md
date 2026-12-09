A letter to the founder who thinks export is for customers who are leaving

Dear founder,

The first person to need your export might be a customer deciding whether to sign.

Ceren Yılmaz runs Klachtlijn, a complaint-handling tool for Dutch housing associations, built in Bolt. Export existed: an on-demand CSV of complaint records.

A prospect's procurement process asked for a full data export as part of a supplier assessment. The file held complaint titles, dates and statuses. It didn't hold:
- the correspondence threads,
- the internal notes,
- the uploaded documents.

For a housing association, those are the substance of every case. The assessment recorded the product as unable to demonstrate data portability, and the deal stalled.

The review found two more problems:
- the export ran inside the web request and timed out for any account over about 4,000 complaints; three existing customers were already there and assumed it was broken, without reporting it,
- generated files sat at a predictable storage path with no expiry, where four months of past exports from every customer were still waiting.

The rebuild made export a background job producing CSV plus JSON plus original attachments, delivered by an expiring authenticated link, with old files removed automatically and export activity logged. The stalled deal completed the following quarter, and the export has since handled two GDPR access requests with no manual work. Export rebuild and storage cleanup: 3 business days.

"I thought export was a feature for customers who were leaving. The first person who actually needed it was a customer trying to decide whether to sign." - Ceren Yılmaz

Make the export complete,
The LaunchStudio team

P.S. Does your export include attachments, or just the rows?

https://launchstudio.eu/en/blog/letting-customers-get-their-data-out-and-why-it-helps-you

#SaaS #GDPR #DataPortability #IndieHacker #LaunchStudio #Manifera
