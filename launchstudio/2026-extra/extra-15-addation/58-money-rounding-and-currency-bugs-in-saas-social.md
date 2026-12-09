Invoices that never added up. A before and after from Cateringbestel.

Esther Bakker built Cateringbestel with Lovable, Supabase and Mollie: companies order lunches and meeting catering from local caterers and pay by monthly invoice. Then finance departments started rejecting invoices because the VAT total didn't match the lines, and one caterer was charged a fraction of a large order's value.

BEFORE ➜ AFTER

Prices stored as floating point numbers ➜ All amounts in integer cents with explicit currencies
Totals calculated in the browser and sent to the backend ➜ One server-side function for checkout, invoices and exports alike
VAT rounded per line on screen, per total in the PDF ➜ VAT per rate group with one rounding step, as agreed with Esther's accountant
"1.250,00" read by parseFloat as 1.25 ➜ Locale-aware parsing that accepts Dutch notation and rejects ambiguous values
Three-decimal partial refunds rejected by Mollie ➜ One conversion function for Mollie's decimal string format
Refunds with no limits ➜ Refunds capped at the remaining refundable amount, idempotent, with credit notes and consistent VAT

Plus a test suite covering mixed rates, awkward prices, Dutch input and partial refunds.

The result: invoice rejections stopped within the first billing cycle. The caterer received a corrected invoice and was charged correctly. Esther's accountant now gets exports that reconcile exactly with Mollie payouts.

Cost: €3,200. Time: 9 business days.

"A one-cent difference sounds trivial until a customer's finance team stops trusting every invoice you send." - Esther Bakker

Where are your app's totals calculated: in the browser or on the server?

https://launchstudio.eu/en/blog/money-rounding-and-currency-bugs-in-saas

#Invoicing #VAT #Mollie #FoodTech #AIFounder #LaunchStudio #Manifera
