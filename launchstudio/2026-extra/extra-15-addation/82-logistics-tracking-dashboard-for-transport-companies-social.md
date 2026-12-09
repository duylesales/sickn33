Does your tracking link show one delivery, or everyone's? Tick what applies:

☐ The tracking URL contains a sequential shipment number.
☐ Changing that number shows another recipient's details.
☐ Proof of delivery photos sit in a public bucket.
☐ Your driver app needs a connection to mark a delivery.
☐ You record vehicle positions permanently, including outside working hours.
☐ Your location table keeps growing, and your dashboard keeps slowing.

How many did you tick? Leverstatus ticked all six.

Erik Janssen works at his family's regional transport company in Venlo, with around 60 trucks delivering for wholesalers and webshops. He built Leverstatus with Cursor and Supabase: shipments imported from the planning system, drivers marking deliveries in a web app, recipients getting tracking links. Before launching it as a premium service, a shipper's IT manager changed the number in a tracking URL and saw other recipients' names, full addresses, delivery contents and senders. Positions were logged every five seconds, permanently, even when drivers took vans home at night, and the location table had grown to tens of millions of rows.

LaunchStudio's fix, 17 business days, €6,900:
✔ Random tokens in tracking links, showing only status, ETA window and a partial address, expiring two weeks after delivery, rate-limited
✔ Shipper portals with Row Level Security, full details only for their own shipments
✔ Private storage with signed links for proof of delivery
✔ An offline-capable driver PWA with signatures, photos and exception codes
✔ Location collected only on active routes during working hours, detailed tracks kept 30 days then aggregated, live positions for planners only
✔ A location table partitioned by day, and the approach agreed with the works council

The result: the premium service launched with eight shippers and grew to 23 within six months. Proof of delivery completeness rose to nearly 100%. The dashboard loads in under a second. And the IT manager who found the problem now recommends the service.

"We built tracking so customers could see their deliveries. For a while, anyone could see everyone's. Fixing that turned a risk into a product we can sell." - Erik Janssen

What happens if someone edits the number in your links?

https://launchstudio.eu/en/blog/logistics-tracking-dashboard-for-transport-companies

#Logistics #Transport #DeliveryTracking #Privacy #AIFounder #LaunchStudio #Manifera
