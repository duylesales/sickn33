Selling physical products from an AI-built storefront? Tick what's true:

☐ Stock is only checked when the order is placed, not reserved at checkout
☐ Order prices aren't frozen once an order exists
☐ VAT is the same rate for every country
☐ EU business customers can't get a reverse-charge invoice
☐ Shipping is one flat fee, wherever the parcel goes

How many did you tick? Bram Tielen ticked all five, the weekend a Dutch interiors newsletter sent 4,000 people to his shop.

Bram makes oak serving boards in a workshop outside Tilburg. He built Houtzicht's storefront with Bolt after a marketplace took too large a cut. In two days he sold nine of a limited run of six, took three German orders (one from a company wanting a proper invoice), and charged €4.95 shipping on an order to Austria that cost him €18.

The fix was mostly plumbing:
✔ Stock reserved at checkout, with a database constraint that makes overselling impossible and a release timer for abandoned checkouts
✔ Orders as immutable records with frozen prices and a full state machine, including partial shipment
✔ VAT rebuilt around country rates, the €10,000 OSS threshold and VIES-validated reverse charge, with an invoice per order
✔ Shipping from a weight-and-zone table, with a carrier integration that prints labels and emails tracking codes
✔ A returns flow with partial refunds and a manual restock check

Fixed price €2,900, live in 11 business days. Houtzicht hasn't oversold since, the German customers got compliant invoices, and by raising his free-delivery threshold Bram gained roughly four euros of margin on every parcel leaving the country.

"I could build the shop. I couldn't build the shop's paperwork, and it turns out the paperwork is most of what a shop is. My accountant is now the calmest person I know." - Bram Tielen

How many of the five could your shop survive on its busiest weekend?

https://launchstudio.eu/en/blog/selling-physical-products-from-an-ai-built-storefront

#Ecommerce #AIFounder #LaunchStudio #Manifera #NoCode #GDPR
