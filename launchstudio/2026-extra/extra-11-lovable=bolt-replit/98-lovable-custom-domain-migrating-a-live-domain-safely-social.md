A letter to the founder about to move their DNS

Dear founder,

The site coming back up doesn't mean the move is done. Inventory everything that uses the domain first.

Vincent Bogaers built Taxatierapport with Lovable, property valuation reporting for nineteen estate agents and four valuation firms around Bergen op Zoom and Roosendaal. Reports are emailed to clients and lenders.

He moved hosting and consolidated DNS at the same provider. He recreated the site records, switched name servers on a Thursday afternoon, and the site came up in twenty minutes.

What hadn't come along:
- the mail exchange records, so for three days every message to the domain was rejected, including the contact address printed on every report, and the address lenders replied to,
- the authentication callback URLs, still naming the old address, so nobody could log in, and agents spent Friday thinking the system was "having a moment",
- the subscription payment webhook, so eleven days of events went unrecorded, including two cancellations that kept access.

Five business days of work:
- mail records restored with SPF, DKIM and DMARC, delivery tested against four providers and checked over the following week,
- the rejected mail couldn't be recovered, so Vincent contacted every agent and the four lenders he could identify,
- callbacks corrected, with both addresses registered during the transition,
- the webhook repointed with signature verification and deduplication, and the eleven days reconciled,
- lower TTLs, a documented zone export and a full inventory of everything using the domain,
- the planned registrar transfer postponed and done separately three weeks later, uneventfully.

€2,800. Vincent estimates the lost email cost him one valuation firm's trust for most of a year.

"The site was up in twenty minutes and I thought I had done it. For three days every email to my company was rejected, including the address printed on every report I had ever sent." - Vincent Bogaers

One change at a time,
The LaunchStudio team

P.S. Could you list everything that depends on your domain right now?

https://launchstudio.eu/en/blog/lovable-custom-domain-migrating-a-live-domain-safely

#DNS #Lovable #CustomDomain #EmailDeliverability #LaunchStudio #Manifera
