A cloud bill that tripled vs one lower than before. Inzichtbord, before and after.

Marek Novotny runs Inzichtbord, a reporting dashboard for logistics companies, built in Lovable on a managed platform. Costs had sat at about €210 a month for a year.

BEFORE ➜ AFTER

A bill of €640, with only two more customers ➜ €185 the following month, with three more customers than before
Assuming costs now scaled with customers and pricing was wrong ➜ The real cause found: database compute, starting the Monday a new customer with 1.4 million shipment records began using the product
An unindexed aggregation across the full table on every page load ➜ Three indexes added, and the aggregation precomputed on a schedule
Eleven-second dashboard loads ➜ Under one second
A customer assuming the product was just slow, and two others noticing general slowness ➜ Slowness gone
A staging environment at production size running continuously for eight months ➜ Staging resized, sleeping outside working hours
Application logs kept forever, at roughly 12GB a month ➜ 30-day log retention

Cost and performance review with fixes: 3 business days.

"I assumed my costs had started scaling with customers and that my pricing was wrong. It was one query, for one customer, that nobody had ever indexed." - Marek Novotny

When your bill jumps, do you check what changed that week before repricing?

https://launchstudio.eu/en/blog/what-to-do-when-your-cloud-bill-doubles

#SaaS #CloudCosts #DevOps #FounderLife #LaunchStudio #Manifera
